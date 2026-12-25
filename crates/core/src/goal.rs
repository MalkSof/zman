//! Goals per client: what the user wants to reach, by when, and whether
//! they are getting there.
//!
//! Progress comes from results, never from activity: money, rate and hours
//! are read from what the app already knows, anything else from the numbers
//! or steps the user (or their assistant) reports. Commits of the client's
//! repositories are shown as evidence of movement, not as progress.
//!
//! Goals are kept apart from `Settings`, under their own key, so a version
//! of the app that does not know them cannot erase them when it saves.

use std::collections::BTreeMap;

use jiff::civil::Date;
use jiff::tz::TimeZone;
use serde::{Deserialize, Serialize};

use crate::client::{self, Client, ClientUsage};
use crate::error::{Error, Result};
use crate::period::{self, Range};
use crate::repo::{self, Commit};
use crate::settings::Settings;
use crate::store::Store;

const KEY: &str = "goals";
const DAY_MS: i64 = 86_400_000;
/// Stretch of past work a new target is compared with.
pub const BASELINE_DAYS: i64 = 90;

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Book {
    pub goals: Vec<Goal>,
    /// Folders of each client's git repositories, on this computer.
    pub repos: BTreeMap<String, Vec<String>>,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Goal {
    pub id: String,
    /// Name of the client, as in `Settings::clients`.
    pub client: String,
    pub title: String,
    /// What will be true when it is reached, in the user's words.
    pub outcome: String,
    /// `YYYY-MM-DD`.
    pub start: String,
    pub due: String,
    pub measure: Option<Measure>,
    pub milestones: Vec<Milestone>,
    /// Oldest first.
    pub checkins: Vec<CheckIn>,
    pub state: State,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Default, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum State {
    #[default]
    Active,
    Done,
    Dropped,
}

/// The number that says whether the goal is reached.
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Measure {
    pub kind: Kind,
    /// The currency for `paid` and `rate`; free text for `manual` ("sales").
    pub unit: String,
    /// Where it stood at the beginning. Always 0 except for `manual`.
    pub from: f64,
    pub target: f64,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Default, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Kind {
    /// Reported in the check-ins.
    #[default]
    Manual,
    /// Money the client paid since the start.
    Paid,
    /// Paid divided by hours since the start.
    Rate,
    /// Hours worked for the client since the start.
    Hours,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Milestone {
    pub title: String,
    /// Day it was finished.
    pub done_on: Option<String>,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct CheckIn {
    pub date: String,
    /// Written by an AI assistant rather than by the user.
    pub by_assistant: bool,
    pub note: String,
    pub next_step: String,
    /// The number of a `manual` measure that day.
    pub value: Option<f64>,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum Status {
    /// The target is reached.
    Reached,
    OnTrack,
    /// Between half and nine tenths of where it should be by today.
    Behind,
    /// Less than half of where it should be.
    AtRisk,
    /// The date passed without reaching it.
    Overdue,
    /// No number and no steps: nobody can tell.
    Unmeasured,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct Assessment {
    pub status: Status,
    /// 0 to 1.
    pub progress: Option<f64>,
    /// Share of the time already gone, 0 to 1: where progress should be.
    pub expected: f64,
    pub current: Option<f64>,
    /// Negative once the date passed.
    pub days_left: i64,
    /// Day it would be reached at the pace so far.
    pub projected: Option<String>,
}

fn invalid<T>(message: impl Into<String>) -> Result<T> {
    Err(Error::Config(message.into()))
}

fn days_between(a: Date, b: Date) -> i64 {
    a.until(b).map_or(0, |span| span.get_days() as i64)
}

impl Goal {
    /// Trims and checks what the user or an assistant wrote.
    fn check(&mut self) -> Result<()> {
        self.title = self.title.trim().to_string();
        self.outcome = self.outcome.trim().to_string();
        self.client = self.client.trim().to_string();
        if self.title.is_empty() {
            return invalid("the goal needs a title");
        }
        if self.client.is_empty() {
            return invalid("the goal needs a client");
        }
        if period::parse_date(&self.due)? <= period::parse_date(&self.start)? {
            return invalid("the date to reach it must be after the start");
        }
        if let Some(m) = &mut self.measure {
            m.unit = m.unit.trim().to_string();
            if matches!(m.kind, Kind::Paid | Kind::Rate) {
                m.unit = if m.unit.is_empty() { "ARS".into() } else { m.unit.to_uppercase() };
                if m.unit.len() != 3 || !m.unit.bytes().all(|b| b.is_ascii_uppercase()) {
                    return invalid("the currency must be a three-letter code, like ARS or USD");
                }
            }
            if m.kind != Kind::Manual {
                m.from = 0.0;
                if m.target <= 0.0 {
                    return invalid("the target must be more than 0");
                }
            }
            if !m.target.is_finite() || !m.from.is_finite() || m.target == m.from {
                return invalid("the target must be different from the starting number");
            }
        }
        self.milestones.retain_mut(|m| {
            m.title = m.title.trim().to_string();
            !m.title.is_empty()
        });
        Ok(())
    }

    fn start_ms(&self, tz: &TimeZone) -> i64 {
        period::parse_date(&self.start).and_then(|d| period::start_of_day(d, tz)).unwrap_or(0)
    }

    /// Whether it is on its way. `usage` is what the client took and paid
    /// since the start.
    pub fn assess(&self, usage: Option<&ClientUsage>, today: Date) -> Assessment {
        let start = period::parse_date(&self.start).unwrap_or(today);
        let due = period::parse_date(&self.due).unwrap_or(today);
        let elapsed = days_between(start, today).max(0);
        let total = days_between(start, due).max(1);
        let expected = (elapsed as f64 / total as f64).clamp(0.0, 1.0);
        let days_left = days_between(today, due);

        let current = self.measure.as_ref().map(|m| match m.kind {
            Kind::Manual => self.checkins.iter().rev().find_map(|c| c.value).unwrap_or(m.from),
            Kind::Hours => usage.map_or(0.0, |u| (u.ms as f64 / 360_000.0).round() / 10.0),
            Kind::Paid | Kind::Rate => usage
                .map(|u| if m.kind == Kind::Paid { &u.paid } else { &u.per_hour })
                .and_then(|list| list.iter().find(|money| money.currency == m.unit))
                .map_or(0.0, |money| money.amount),
        });
        // The number is the result; the steps are only the way there, so
        // they count when there is no number.
        let progress = match (&self.measure, current) {
            (Some(m), Some(now)) => Some((now - m.from) / (m.target - m.from)),
            _ if !self.milestones.is_empty() => {
                Some(self.milestones.iter().filter(|m| m.done_on.is_some()).count() as f64 / self.milestones.len() as f64)
            }
            _ => None,
        };

        // A rate does not build up over time: it is there or it is not.
        let is_rate = self.measure.as_ref().is_some_and(|m| m.kind == Kind::Rate);
        let should_be = if is_rate && elapsed > 0 { 1.0 } else { expected };
        let status = match progress {
            None => Status::Unmeasured,
            Some(p) if p >= 1.0 => if is_rate && days_left > 0 { Status::OnTrack } else { Status::Reached },
            Some(_) if days_left < 0 => Status::Overdue,
            // Too soon to call: the first tenth of the time.
            Some(_) if expected < 0.1 => Status::OnTrack,
            Some(p) if p >= should_be * 0.9 => Status::OnTrack,
            Some(p) if p >= should_be * 0.5 => Status::Behind,
            Some(_) => Status::AtRisk,
        };
        let projected = progress
            .filter(|p| !is_rate && *p > 0.0 && *p < 1.0 && elapsed >= 3)
            .map(|p| (elapsed as f64 / p).ceil() as i64)
            .filter(|days| *days < 3650)
            .and_then(|days| period::add_days(start, days).ok())
            // Something not finished yet cannot have been finished before today.
            .map(|date| date.max(today).to_string());
        Assessment { status, progress: progress.map(|p| p.clamp(0.0, 1.0)), expected, current, days_left, projected }
    }
}

impl Book {
    pub fn load(store: &Store) -> Result<Book> {
        // Unlike the settings, unreadable goals are an error: starting from
        // an empty list would erase them on the next save.
        match store.meta_get(KEY)? {
            Some(text) => Ok(serde_json::from_str(&text)?),
            None => Ok(Book::default()),
        }
    }

    pub fn save(&self, store: &Store) -> Result<()> {
        store.meta_set(KEY, &serde_json::to_string(self)?)
    }

    pub fn goal_mut(&mut self, id: &str) -> Result<&mut Goal> {
        self.goals.iter_mut().find(|g| g.id == id).ok_or_else(|| Error::Config(format!("there is no goal with id \"{id}\"")))
    }

    /// Adds a goal, or replaces what the user edits of an existing one: its
    /// check-ins and state have their own functions. Returns its id.
    pub fn put(&mut self, mut goal: Goal) -> Result<String> {
        goal.check()?;
        if goal.id.is_empty() {
            goal.id = ulid::Ulid::generate().to_string();
            goal.checkins.clear();
            goal.state = State::Active;
            let id = goal.id.clone();
            self.goals.push(goal);
            return Ok(id);
        }
        let current = self.goal_mut(&goal.id)?;
        goal.checkins = std::mem::take(&mut current.checkins);
        goal.state = current.state;
        let id = goal.id.clone();
        *current = goal;
        Ok(id)
    }

    pub fn check_in(&mut self, id: &str, mut entry: CheckIn) -> Result<()> {
        let goal = self.goal_mut(id)?;
        entry.note = entry.note.trim().to_string();
        entry.next_step = entry.next_step.trim().to_string();
        if entry.value.is_some() && goal.measure.as_ref().is_none_or(|m| m.kind != Kind::Manual) {
            return invalid("this goal has no number to report: it is measured automatically or by its steps");
        }
        if entry.value.is_some_and(|v| !v.is_finite()) {
            return invalid("the number is not valid");
        }
        if entry.note.is_empty() && entry.next_step.is_empty() && entry.value.is_none() {
            return invalid("the check-in is empty");
        }
        goal.checkins.push(entry);
        Ok(())
    }

    pub fn set_milestone(&mut self, id: &str, index: usize, done_on: Option<String>) -> Result<()> {
        let goal = self.goal_mut(id)?;
        let Some(milestone) = goal.milestones.get_mut(index) else {
            return invalid(format!("the goal has no step number {index}"));
        };
        // Marking twice keeps the day it was really finished.
        if done_on.is_none() || milestone.done_on.is_none() {
            milestone.done_on = done_on;
        }
        Ok(())
    }

    /// Links the repository `path` is in to a client. Returns its folder.
    pub fn link_repo(&mut self, client: &str, path: &str) -> Result<String> {
        let root = repo::root(std::path::Path::new(path)).map_err(Error::Config)?.display().to_string();
        let list = self.repos.entry(client.to_string()).or_default();
        if !list.iter().any(|p| p.eq_ignore_ascii_case(&root)) {
            list.push(root.clone());
        }
        Ok(root)
    }

    pub fn unlink_repo(&mut self, client: &str, path: &str) {
        if let Some(list) = self.repos.get_mut(client) {
            list.retain(|p| p != path);
        }
        self.repos.retain(|_, list| !list.is_empty());
    }

    pub fn rename_client(&mut self, from: &str, to: &str) {
        for goal in self.goals.iter_mut().filter(|g| g.client == from) {
            goal.client = to.to_string();
        }
        if let Some(moved) = self.repos.remove(from) {
            self.repos.entry(to.to_string()).or_default().extend(moved);
        }
    }
}

/// Follows clients renamed in place in the editor, so their goals and
/// repositories stay with them.
pub fn follow_renames(store: &Store, before: &[Client], after: &[Client]) -> Result<()> {
    let renamed: Vec<(&str, &str)> = if before.len() == after.len() {
        before
            .iter()
            .zip(after)
            .map(|(a, b)| (a.name.as_str(), b.name.as_str()))
            .filter(|(a, b)| a != b && !after.iter().any(|c| c.name == *a) && !before.iter().any(|c| c.name == *b))
            .collect()
    } else {
        Vec::new()
    };
    if renamed.is_empty() {
        return Ok(());
    }
    let mut book = Book::load(store)?;
    for (from, to) in renamed {
        book.rename_client(from, to);
    }
    book.save(store)
}

/// Movement in the client's repositories since the goal started.
#[derive(Debug, Clone, PartialEq, Default, Serialize)]
pub struct Activity {
    pub commits: usize,
    pub commits_last_7_days: usize,
    pub last_commit_ms: Option<i64>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct GoalView {
    #[serde(flatten)]
    pub goal: Goal,
    pub assessment: Assessment,
    /// Hours for the client since the start of the goal.
    pub ms: i64,
    /// Absent when the client has no repository linked.
    pub activity: Option<Activity>,
    /// Newest first. Not part of the JSON: ask for them on purpose.
    #[serde(skip)]
    pub commits: Vec<Commit>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct ClientView {
    pub name: String,
    pub own: bool,
    pub repos: Vec<RepoView>,
    /// The last `BASELINE_DAYS` days, to judge how ambitious a target is.
    pub baseline: Option<ClientUsage>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct RepoView {
    pub path: String,
    pub name: String,
    /// Why it could not be read, if it could not.
    pub error: Option<String>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct Overview {
    pub today: String,
    pub baseline_days: i64,
    pub goals: Vec<GoalView>,
    pub clients: Vec<ClientView>,
}

/// Every goal with where it stands today.
pub fn overview(store: &Store, now_ms: i64, tz: &TimeZone) -> Result<Overview> {
    let book = Book::load(store)?;
    let clients = Settings::load(store)?.clients;
    let today = period::date_of(now_ms, tz);
    let baseline_start = now_ms - BASELINE_DAYS * DAY_MS;
    let first_ms = book.goals.iter().map(|g| g.start_ms(tz)).fold(baseline_start, i64::min);
    let events = store.events_between(Range { start_ms: first_ms, end_ms: now_ms })?;
    // Payments dated today count from midnight, so the range ends now.
    let mut reports: BTreeMap<i64, client::ClientReport> = BTreeMap::new();
    for start_ms in book.goals.iter().map(|g| g.start_ms(tz)).chain([baseline_start]) {
        reports
            .entry(start_ms)
            .or_insert_with(|| client::report(&events, Range { start_ms, end_ms: now_ms.max(start_ms) }, &clients, tz));
    }
    let usage = |start_ms: i64, name: &str| reports[&start_ms].clients.iter().find(|c| c.name == name);

    // Each repository is read once, from its client's earliest goal.
    let mut errors: BTreeMap<&str, String> = BTreeMap::new();
    let mut commits: BTreeMap<&str, Vec<Commit>> = BTreeMap::new();
    for (name, paths) in &book.repos {
        let since = book.goals.iter().filter(|g| g.client == *name).map(|g| g.start_ms(tz)).min().unwrap_or(baseline_start);
        let mut all = Vec::new();
        for path in paths {
            match repo::commits_since(path, since) {
                Ok(list) => all.extend(list),
                Err(problem) => {
                    errors.insert(path, problem);
                }
            }
        }
        all.sort_by(|a, b| b.at_ms.cmp(&a.at_ms));
        commits.insert(name, all);
    }

    let goals = book
        .goals
        .iter()
        .map(|goal| {
            let start_ms = goal.start_ms(tz);
            let used = usage(start_ms, &goal.client);
            let own: Option<Vec<Commit>> =
                commits.get(goal.client.as_str()).map(|list| list.iter().filter(|c| c.at_ms >= start_ms).cloned().collect());
            GoalView {
                assessment: goal.assess(used, today),
                ms: used.map_or(0, |u| u.ms),
                activity: own.as_ref().map(|list| Activity {
                    commits: list.len(),
                    commits_last_7_days: list.iter().filter(|c| c.at_ms >= now_ms - 7 * DAY_MS).count(),
                    last_commit_ms: list.first().map(|c| c.at_ms),
                }),
                commits: own.unwrap_or_default(),
                goal: goal.clone(),
            }
        })
        .collect();
    let clients = clients
        .iter()
        .map(|c| ClientView {
            name: c.name.clone(),
            own: c.own,
            repos: book
                .repos
                .get(&c.name)
                .into_iter()
                .flatten()
                .map(|path| RepoView { path: path.clone(), name: repo::name(path), error: errors.get(path.as_str()).cloned() })
                .collect(),
            baseline: usage(baseline_start, &c.name).cloned(),
        })
        .collect();
    Ok(Overview { today: today.to_string(), baseline_days: BASELINE_DAYS, goals, clients })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::client::{Money, Payment};
    use crate::event::Event;

    fn date(text: &str) -> Date {
        period::parse_date(text).unwrap()
    }

    /// Ten days long, so a day is a tenth.
    fn goal(measure: Option<Measure>) -> Goal {
        Goal {
            client: "Acme".into(),
            title: "Launch".into(),
            start: "2026-11-01".into(),
            due: "2026-11-11".into(),
            measure,
            ..Goal::default()
        }
    }

    fn measure(kind: Kind, from: f64, target: f64) -> Option<Measure> {
        Some(Measure { kind, unit: "USD".into(), from, target })
    }

    fn paid(amount: f64) -> ClientUsage {
        let money = |amount| vec![Money { currency: "USD".into(), amount }];
        ClientUsage { name: "Acme".into(), own: false, ms: 10 * 3_600_000, paid: money(amount), per_hour: money(amount / 10.0) }
    }

    #[test]
    fn status_compares_progress_with_the_time_gone() {
        let g = goal(measure(Kind::Paid, 0.0, 1000.0));
        let at = |amount: f64, day: &str| g.assess(Some(&paid(amount)), date(day)).status;
        assert_eq!(at(0.0, "2026-11-01"), Status::OnTrack);
        assert_eq!(at(450.0, "2026-11-06"), Status::OnTrack);
        assert_eq!(at(300.0, "2026-11-06"), Status::Behind);
        assert_eq!(at(100.0, "2026-11-06"), Status::AtRisk);
        assert_eq!(at(1000.0, "2026-11-06"), Status::Reached);
        assert_eq!(at(900.0, "2026-11-12"), Status::Overdue);
        assert_eq!(g.assess(None, date("2026-11-06")).current, Some(0.0));

        let a = g.assess(Some(&paid(250.0)), date("2026-11-06"));
        assert_eq!((a.progress, a.expected, a.days_left), (Some(0.25), 0.5, 5));
        // A quarter in 5 days: 20 days in all.
        assert_eq!(a.projected.as_deref(), Some("2026-11-21"));
        // Another currency is not added up.
        let mut other = paid(1000.0);
        other.paid[0].currency = "ARS".into();
        assert_eq!(g.assess(Some(&other), date("2026-11-06")).current, Some(0.0));
    }

    #[test]
    fn a_rate_is_held_not_accumulated() {
        let g = goal(measure(Kind::Rate, 0.0, 50.0));
        let a = g.assess(Some(&paid(500.0)), date("2026-11-04"));
        assert_eq!((a.status, a.current, a.projected), (Status::OnTrack, Some(50.0), None));
        // 60% of the rate is behind, however little time has gone.
        assert_eq!(g.assess(Some(&paid(300.0)), date("2026-11-03")).status, Status::Behind);
        assert_eq!(g.assess(Some(&paid(500.0)), date("2026-11-11")).status, Status::Reached);
    }

    #[test]
    fn manual_numbers_come_from_checkins_and_may_go_down() {
        let mut book = Book::default();
        let id = book.put(goal(measure(Kind::Manual, 8.0, 2.0))).unwrap();
        assert_eq!(book.goals[0].assess(None, date("2026-11-06")).progress, Some(0.0));
        book.check_in(&id, CheckIn { value: Some(5.0), ..CheckIn::default() }).unwrap();
        book.check_in(&id, CheckIn { note: "no number today".into(), ..CheckIn::default() }).unwrap();
        let a = book.goals[0].assess(None, date("2026-11-06"));
        assert_eq!((a.progress, a.current, a.status), (Some(0.5), Some(5.0), Status::OnTrack));
    }

    #[test]
    fn steps_count_only_without_a_number() {
        let steps = vec![
            Milestone { title: "a".into(), done_on: Some("2026-11-02".into()) },
            Milestone { title: "b".into(), done_on: None },
        ];
        let mut g = Goal { milestones: steps, ..goal(None) };
        assert_eq!(g.assess(None, date("2026-11-06")).progress, Some(0.5));
        g.measure = measure(Kind::Paid, 0.0, 100.0);
        assert_eq!(g.assess(None, date("2026-11-06")).progress, Some(0.0));
        assert_eq!(goal(None).assess(None, date("2026-11-06")).status, Status::Unmeasured);
    }

    #[test]
    fn editing_keeps_the_history() {
        let mut book = Book::default();
        let id = book.put(goal(None)).unwrap();
        book.check_in(&id, CheckIn { note: "started".into(), ..CheckIn::default() }).unwrap();
        book.put(Goal { id: id.clone(), title: " Bigger ".into(), ..goal(None) }).unwrap();
        assert_eq!(book.goals.len(), 1);
        assert_eq!(book.goals[0].title, "Bigger");
        assert_eq!(book.goals[0].checkins.len(), 1);

        assert!(book.put(Goal { due: "2026-11-01".into(), ..goal(None) }).is_err());
        assert!(book.put(Goal { title: " ".into(), ..goal(None) }).is_err());
        assert!(book.put(goal(measure(Kind::Hours, 0.0, 0.0))).is_err());
        assert!(book.put(Goal { id: "nope".into(), ..goal(None) }).is_err());
        assert!(book.check_in(&id, CheckIn { value: Some(1.0), ..CheckIn::default() }).is_err());
        assert!(book.check_in(&id, CheckIn::default()).is_err());
        assert!(book.set_milestone(&id, 0, None).is_err());
    }

    #[test]
    fn overview_joins_goals_with_hours_and_payments() {
        let store = Store::open_in_memory().unwrap();
        // 2026-11-20T00:00:00Z.
        let day = 1_795_132_800_000;
        let hour = 3_600_000;
        store
            .insert_event(&Event {
                id: "a".into(),
                device_id: "d".into(),
                start_ms: day + 9 * hour,
                duration_ms: 2 * hour,
                app: "code.exe".into(),
                title: "main.rs - acme - Visual Studio Code".into(),
                data: serde_json::json!({}),
                updated_at_ms: day,
            })
            .unwrap();
        let acme = Client {
            name: "Acme".into(),
            keywords: vec!["acme".into()],
            payments: vec![
                Payment { date: "2026-11-20".into(), amount: 100.0, currency: "USD".into(), note: String::new() },
                Payment { date: "2026-11-01".into(), amount: 700.0, currency: "USD".into(), note: String::new() },
            ],
            ..Client::default()
        };
        let mut settings = Settings { clients: vec![acme.clone()], ..Settings::default() };
        settings.save(&store).unwrap();
        let mut book = Book::default();
        book.put(Goal { start: "2026-11-19".into(), due: "2026-11-29".into(), ..goal(measure(Kind::Paid, 0.0, 1000.0)) }).unwrap();
        book.repos.insert("Acme".into(), vec!["/does/not/exist".into()]);
        book.save(&store).unwrap();

        let view = overview(&store, day + 12 * hour, &TimeZone::UTC).unwrap();
        // Only what was paid since the goal started counts for it.
        assert_eq!(view.goals[0].assessment.current, Some(100.0));
        assert_eq!(view.goals[0].ms, 2 * hour);
        assert_eq!(view.clients[0].baseline.as_ref().unwrap().paid[0].amount, 800.0);
        assert!(view.clients[0].repos[0].error.is_some());

        // Saving settings does not touch goals, and a rename is followed.
        let before = settings.clients.clone();
        settings.clients[0].name = "Acme SA".into();
        settings.save(&store).unwrap();
        follow_renames(&store, &before, &settings.clients).unwrap();
        let book = Book::load(&store).unwrap();
        assert_eq!(book.goals[0].client, "Acme SA");
        assert!(book.repos.contains_key("Acme SA"));
    }
}
