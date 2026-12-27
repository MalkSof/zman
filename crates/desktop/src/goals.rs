//! Commands of the OKR card and its dialog (see `zman_core::goal`).

use jiff::tz::TimeZone;
use serde_json::{Value, json};
use tauri::{AppHandle, Manager, State};
use tauri_plugin_dialog::DialogExt;
use zman_core::goal::{self, Book, CheckIn, Goal};
use zman_core::{Config, Lang, Store, now_ms, period, repo};

use crate::{AppState, open_store};

/// Commits shown in the dialog of a goal.
const RECENT_COMMITS: usize = 6;

fn text(e: zman_core::Error) -> String {
    match e {
        // These messages are written for the person: no prefix.
        zman_core::Error::Config(message) => message,
        other => other.to_string(),
    }
}

fn goals_json(store: &Store) -> Result<Value, String> {
    let view = goal::overview(store, now_ms(), &TimeZone::system()).map_err(text)?;
    let mut out = json!(view);
    for (i, goal) in view.goals.iter().enumerate() {
        out["goals"][i]["recent_commits"] = json!(goal.commits.iter().take(RECENT_COMMITS).collect::<Vec<_>>());
    }
    Ok(out)
}

/// Changes the goals and returns how everything stands afterwards.
fn change(state: &AppState, edit: impl FnOnce(&mut Book) -> zman_core::Result<()>) -> Result<Value, String> {
    let store = open_store(state)?;
    let mut book = Book::load(&store).map_err(text)?;
    edit(&mut book).map_err(text)?;
    book.save(&store).map_err(text)?;
    share(state);
    goals_json(&store)
}

/// Tells the web panel in the background; offline, the next sync does.
fn share(state: &AppState) {
    let paths = state.paths.clone();
    std::thread::spawn(move || {
        let config = Config::load(&paths.config_file).unwrap_or_default();
        let sent = Store::open(&paths.db_file).map_err(|e| e.to_string()).and_then(|store| zman_daemon::sync::okrs(&store, &config));
        if let Err(problem) = sent {
            eprintln!("zman: the OKRs will be sent later: {problem}");
        }
    });
}

fn today() -> String {
    period::today(&TimeZone::system()).to_string()
}

#[tauri::command(async)]
pub fn get_goals(state: State<'_, AppState>) -> Result<Value, String> {
    goals_json(&open_store(&state)?)
}

/// Creates the goal, or saves what was edited. Adds `saved_id` to the reply.
#[tauri::command(async)]
pub fn save_goal(state: State<'_, AppState>, goal: Goal) -> Result<Value, String> {
    let mut id = String::new();
    let mut reply = change(&state, |book| {
        id = book.put(goal)?;
        Ok(())
    })?;
    reply["saved_id"] = json!(id);
    Ok(reply)
}

/// Saves the plan of a year ("2027").
#[tauri::command(async)]
pub fn save_year(state: State<'_, AppState>, year: String, plan: goal::Year) -> Result<Value, String> {
    change(&state, |book| book.put_year(&year, plan))
}

#[tauri::command(async)]
pub fn check_in_goal(state: State<'_, AppState>, id: String, entry: CheckIn) -> Result<Value, String> {
    change(&state, |book| book.check_in(&id, CheckIn { date: today(), by_assistant: false, ..entry }))
}

#[tauri::command(async)]
pub fn set_initiative(state: State<'_, AppState>, id: String, index: usize, done: bool) -> Result<Value, String> {
    change(&state, |book| book.set_initiative(&id, index, done.then(today)))
}

/// Grades it (`done`) or drops it, with what was learned.
#[tauri::command(async)]
pub fn close_goal(state: State<'_, AppState>, id: String, value: goal::State, learned: String) -> Result<Value, String> {
    let store = open_store(&state)?;
    goal::close(&store, &id, value, &learned, now_ms(), &TimeZone::system()).map_err(text)?;
    share(&state);
    goals_json(&store)
}

#[tauri::command(async)]
pub fn reopen_goal(state: State<'_, AppState>, id: String) -> Result<Value, String> {
    change(&state, |book| book.reopen(&id))
}

#[tauri::command(async)]
pub fn delete_goal(state: State<'_, AppState>, id: String) -> Result<Value, String> {
    change(&state, |book| {
        book.delete(&id);
        Ok(())
    })
}

/// Lets the user choose the folder of a repository and links it to the
/// client. Choosing nothing changes nothing.
#[tauri::command(async)]
pub fn link_repo(app: AppHandle, state: State<'_, AppState>, client: String) -> Result<Value, String> {
    let mut picker = app.dialog().file();
    if let Some(window) = app.get_webview_window("main") {
        picker = picker.set_parent(&window);
    }
    let Some(folder) = picker.blocking_pick_folder() else {
        return goals_json(&open_store(&state)?);
    };
    let folder = folder.into_path().map_err(|e| e.to_string())?;
    if let Err(problem) = repo::root(&folder) {
        return Err(not_a_repo(&folder, &problem, *state.lang.lock().unwrap()));
    }
    change(&state, |book| book.link_repo(&client, &folder.display().to_string()).map(|_| ()))
}

/// Says why a folder was refused and, when it holds repositories, which.
fn not_a_repo(folder: &std::path::Path, problem: &str, lang: Lang) -> String {
    let mut inside: Vec<String> = std::fs::read_dir(folder)
        .into_iter()
        .flatten()
        .flatten()
        .filter(|entry| entry.path().join(".git").exists())
        .map(|entry| entry.file_name().to_string_lossy().into_owned())
        .collect();
    inside.sort();
    if !inside.is_empty() {
        inside.truncate(8);
        let names = inside.join(", ");
        return match lang {
            Lang::En => format!("That folder is not a repository, but it has some inside. Choose one of them: {names}"),
            Lang::Es => format!("Esa carpeta no es un repositorio, pero tiene varios adentro. Elegí uno: {names}"),
        };
    }
    match lang {
        Lang::En => format!("That folder is not a git repository ({problem})"),
        Lang::Es => format!("Esa carpeta no es un repositorio de git ({problem})"),
    }
}

#[tauri::command(async)]
pub fn unlink_repo(state: State<'_, AppState>, client: String, path: String) -> Result<Value, String> {
    change(&state, |book| {
        book.unlink_repo(&client, &path);
        Ok(())
    })
}
