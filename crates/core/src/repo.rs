//! Reads what happened in a client's git repositories: when commits were
//! made and their subject lines. It only runs `git log` and `git rev-parse`
//! on this computer; it never fetches, writes, or reads the code itself.

use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};

use serde::Serialize;

/// More than this in one repository is only counted up to here.
const MAX_COMMITS: usize = 5000;

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct Commit {
    /// Name of the repository's folder.
    pub repo: String,
    pub hash: String,
    pub at_ms: i64,
    pub subject: String,
}

fn git(dir: &Path, args: &[&str]) -> Result<String, String> {
    let mut command = Command::new("git");
    command
        .arg("-C")
        .arg(dir)
        // Settings of the repository must not start other programs.
        .args(["-c", "core.fsmonitor=false", "-c", "log.showSignature=false", "--no-pager"])
        .args(args)
        .env("GIT_OPTIONAL_LOCKS", "0")
        .env("GIT_TERMINAL_PROMPT", "0")
        .stdin(Stdio::null());
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        // CREATE_NO_WINDOW: no console flashes over the user's screen.
        command.creation_flags(0x0800_0000);
    }
    let out = command.output().map_err(|e| match e.kind() {
        std::io::ErrorKind::NotFound => "git is not installed on this computer".to_string(),
        _ => e.to_string(),
    })?;
    if !out.status.success() {
        let problem = String::from_utf8_lossy(&out.stderr);
        return Err(problem.lines().next().unwrap_or("git failed").to_string());
    }
    Ok(String::from_utf8_lossy(&out.stdout).into_owned())
}

/// The top folder of the repository `path` is in.
pub fn root(path: &Path) -> Result<PathBuf, String> {
    if !path.is_dir() {
        return Err(format!("the folder does not exist: {}", path.display()));
    }
    let top = git(path, &["rev-parse", "--show-toplevel"])?;
    let top = top.trim();
    if top.is_empty() {
        return Err(format!("not a git repository with files: {}", path.display()));
    }
    Ok(PathBuf::from(if cfg!(windows) { top.replace('/', "\\") } else { top.to_string() }))
}

pub fn name(path: &str) -> String {
    path.trim_end_matches(['/', '\\']).rsplit(['/', '\\']).next().unwrap_or(path).to_string()
}

/// Commits since `since_ms` on every branch known here, merges left out,
/// newest first.
pub fn commits_since(path: &str, since_ms: i64) -> Result<Vec<Commit>, String> {
    if !Path::new(path).is_dir() {
        return Err(format!("the folder does not exist: {path}"));
    }
    let since = format!("--since=@{}", since_ms.max(1000) / 1000);
    let limit = format!("--max-count={MAX_COMMITS}");
    let text = git(
        Path::new(path),
        &["log", "--branches", "--remotes", "--no-merges", "--no-color", &since, &limit, "--format=%h%x1f%ct%x1f%s"],
    )?;
    let repo = name(path);
    let mut commits: Vec<Commit> = text
        .lines()
        .filter_map(|line| {
            let mut parts = line.splitn(3, '\u{1f}');
            let hash = parts.next()?.to_string();
            let at_ms = parts.next()?.parse::<i64>().ok()? * 1000;
            Some(Commit { repo: repo.clone(), hash, at_ms, subject: parts.next()?.to_string() })
        })
        .collect();
    commits.sort_by(|a, b| b.at_ms.cmp(&a.at_ms));
    Ok(commits)
}

#[cfg(test)]
mod tests {
    use super::*;

    /// A repository in a temporary folder, removed at the end.
    struct Temp(PathBuf);
    impl Drop for Temp {
        fn drop(&mut self) {
            let _ = std::fs::remove_dir_all(&self.0);
        }
    }

    fn commit(dir: &Path, subject: &str, secs: i64) {
        let date = format!("@{secs} +0000");
        let ok = Command::new("git")
            .arg("-C")
            .arg(dir)
            .args(["-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"])
            .args(["commit", "--quiet", "--allow-empty", "-m", subject])
            .env("GIT_AUTHOR_DATE", &date)
            .env("GIT_COMMITTER_DATE", &date)
            .status()
            .unwrap();
        assert!(ok.success());
    }

    #[test]
    fn reads_commits_of_a_repository() {
        let dir = std::env::temp_dir().join(format!("zman-repo-{}", ulid::Ulid::generate()));
        std::fs::create_dir_all(dir.join("src")).unwrap();
        let temp = Temp(dir);
        let path = temp.0.display().to_string();
        git(&temp.0, &["init", "--quiet"]).unwrap();
        // A repository with nothing in it yet is fine.
        assert_eq!(commits_since(&path, 0).unwrap(), vec![]);

        commit(&temp.0, "Before the goal", 1_795_000_000);
        commit(&temp.0, "Checkout: \"pay\" | it's live", 1_796_000_000);
        commit(&temp.0, "Second step", 1_796_100_000);
        let found = commits_since(&path, 1_795_900_000_000).unwrap();
        assert_eq!(found.len(), 2);
        assert_eq!(found[0].subject, "Second step");
        assert_eq!(found[1].subject, "Checkout: \"pay\" | it's live");
        assert_eq!(found[1].at_ms, 1_796_000_000_000);
        assert_eq!(found[0].repo, name(&path));

        // A folder inside the repository leads to its top.
        assert_eq!(name(&root(&temp.0.join("src")).unwrap().display().to_string()), name(&path));
        assert!(commits_since(&format!("{path}-missing"), 0).is_err());
    }
}
