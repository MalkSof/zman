//! OKRs per client: an objective, the key results that prove it was reached,
//! and whether they are getting there.
//!
//! The rules are the usual ones of the method:
//! - The objective says where to go, in words. One to five key results say,
//!   in numbers, whether it was reached.
//! - They live in a cycle, normally a quarter, with a check-in every week.
//! - Each key result scores from 0 to 1 and the objective is their average.
//!   An aspirational objective succeeds at 0.7; a committed one, at 1.
//! - Initiatives are the work done to move the key results. They never score.
//! - A cycle ends with a grade and what was learned.
//!
//! Scores come from results, never from activity: money and rate are read
//! from what the app already knows, anything else from the numbers reported
//! in the check-ins. Commits of the client's repositories are evidence of
//! movement, not progress.
//!
//! They are kept apart from `Settings`, under their own key, so a version
//! of the app that does not know them cannot erase them when it saves.

use std::collections::BTreeMap;

use jiff::civil::Date;
use jiff::tz::TimeZone;
use serde::{Deserialize, Serialize};

use crate::client::{self, Client, ClientReport, ClientUsage, Money};
use crate::error::{Error, Result};
use crate::lang::Lang;
use crate::event::Event;
use crate::period::{self, Range};
use crate::repo::{self, Commit};
use crate::settings::Settings;
use crate::store::Store;

const KEY: &str = "goals";
const DAY_MS: i64 = 86_400_000;
/// Stretch of past work a new target is compared with.
pub const BASELINE_DAYS: i64 = 90;
/// More than this and none of them is the focus.
pub const MAX_KEY_RESULTS: usize = 5;
/// Days between check-ins.
const CHECK_IN_EVERY: i64 = 7;

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Book {
    pub goals: Vec<Goal>,
    /// Folders of each client's git repositories, on this computer.
    pub repos: BTreeMap<String, Vec<String>>,
    /// Goals deleted, with when: another copy must not bring them back.
    pub deleted: BTreeMap<String, i64>,
    /// The plan for each year ("2027"), where the goals come from.
    pub years: BTreeMap<String, Year>,
}

/// The plan for a year, in four steps: what was good about the last one,
/// what hurts today, the life wanted a year from now, and the way back from
/// there to this week.
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Year {
    pub thanks: Vec<Thanks>,
    /// What bothers them, and its root cause.
    pub frustrations: Vec<Pair>,
    /// Whom they envy in a good way, and what of theirs they want.
    pub envies: Vec<Pair>,
    /// The life a year from now, in the present tense.
    pub vision: String,
    /// What they want in each area by the end of the year.
    pub areas: BTreeMap<Area, String>,
    pub half: String,
    pub quarter: String,
    pub habits: String,
    pub week: String,
    /// Day the goal of the week was set.
    pub week_set: String,
    pub week_done: bool,
    pub updated_ms: i64,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Thanks {
    /// `YYYY-MM`.
    pub month: String,
    pub text: String,
    /// `experience`, `person` or `thing`.
    pub kind: String,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Pair {
    pub what: String,
    pub why: String,
}

impl Year {
    fn check(&mut self) -> Result<()> {
        self.thanks.retain(|t| !t.text.trim().is_empty());
        self.areas.retain(|_, text| !text.trim().is_empty());
        for list in [&mut self.frustrations, &mut self.envies] {
            list.retain(|p| !p.what.trim().is_empty() || !p.why.trim().is_empty());
        }
        if self.thanks.len() + self.frustrations.len() + self.envies.len() > 300 || serde_json::to_string(self)?.len() > 100_000 {
            return invalid("the plan of the year is too long");
        }
        Ok(())
    }
}

/// What two copies of the goals tell each other: this computer and the web
/// panel. Folders and commit subjects are not in it.
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Shared {
    pub goals: Vec<Goal>,
    pub deleted: BTreeMap<String, i64>,
    pub years: BTreeMap<String, Year>,
    /// Counts of commits by goal id: only the computer has repositories.
    pub activity: BTreeMap<String, Activity>,
    /// Kept by the web panel alone: whether the assistants connected through
    /// it may read and write all this.
    pub assistants: bool,
}

/// An objective with its key results.
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Goal {
    pub id: String,
    /// Name of the client, as in `Settings::clients`. Empty when it is
    /// about an area of life.
    pub client: String,
    pub area: Option<Area>,
    /// The objective: where to go, in words.
    pub title: String,
    /// Why it matters now.
    pub why: String,
    pub ambition: Ambition,
    /// The cycle, both days included. `YYYY-MM-DD`.
    pub start: String,
    pub due: String,
    pub key_results: Vec<KeyResult>,
    pub initiatives: Vec<Initiative>,
    /// Oldest first.
    pub checkins: Vec<CheckIn>,
    pub state: State,
    /// Present once it is closed.
    pub closing: Option<Closing>,
    /// Where it stood each week, recorded without anyone asking. Oldest first.
    pub history: Vec<Snapshot>,
    /// Last change made by a person or an assistant: the newest copy wins.
    pub updated_ms: i64,
}

/// The standing of a goal in one week.
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Snapshot {
    /// Monday of the week.
    pub week: String,
    /// The last day of that week it was looked at.
    pub date: String,
    pub score: f64,
}

/// What a goal is about when it is not about a client.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Area {
    Spiritual,
    Money,
    Projects,
    Health,
    Family,
    Learning,
    Rest,
}

impl Area {
    pub fn name(self, lang: Lang) -> &'static str {
        let (en, es) = match self {
            Area::Spiritual => ("Spiritual", "Espiritual"),
            Area::Money => ("Money", "Económica"),
            Area::Projects => ("Projects", "Proyectos"),
            Area::Health => ("Health", "Salud"),
            Area::Family => ("Family and friends", "Familia y amigos"),
            Area::Learning => ("Learning", "Aprender"),
            Area::Rest => ("Rest and fun", "Descanso y disfrute"),
        };
        lang.pick(en, es)
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Default, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Ambition {
    /// A stretch: nobody knows yet how to get there, and 0.7 is a success.
    #[default]
    Aspirational,
    /// A promise: it has to reach 1.
    Committed,
}

impl Ambition {
    /// Score from which the objective counts as achieved.
    pub fn success(self) -> f64 {
        match self {
            Ambition::Aspirational => 0.7,
            Ambition::Committed => 1.0,
        }
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Default, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum State {
    #[default]
    Active,
    /// Its cycle was graded.
    Done,
    Dropped,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct KeyResult {
    pub id: String,
    /// May be empty when it is measured automatically.
    pub title: String,
    pub kind: Kind,
    /// The currency for `paid` and `rate`; free text for `manual` ("sales").
    pub unit: String,
    /// Where it stood at the beginning. Always 0 for `paid`.
    pub from: f64,
    pub target: f64,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Default, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum Kind {
    /// Reported in the check-ins.
    #[default]
    Manual,
    /// Money the client paid during the cycle.
    Paid,
    /// Paid divided by hours during the cycle.
    Rate,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Initiative {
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
    pub updates: Vec<Update>,
}

/// What a check-in says about one key result.
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Update {
    /// Id of the key result.
    pub key_result: String,
    /// Only for `manual` ones.
    pub value: Option<f64>,
    /// How sure they are of reaching it, 1 to 10.
    pub confidence: Option<u8>,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
pub struct Closing {
    pub date: String,
    pub learned: String,
    /// Where each key result ended, by id: what is recorded later does not
    /// change a grade already given.
    pub values: BTreeMap<String, f64>,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum Status {
    /// Its cycle has not begun.
    NotStarted,
    /// The score is already a success.
    Reached,
    OnTrack,
    /// Between half and nine tenths of where it should be by today.
    Behind,
    /// Less than half of where it should be.
    AtRisk,
    /// The cycle ended below a success.
    Missed,
}

/// What the method would point out about an objective.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum Advice {
    /// Numbers belong in the key results.
    NumberInObjective,
    /// One key result rarely proves an objective.
    FewKeyResults,
    /// An aspirational target reached early was not aspirational.
    TooEasy,
    /// Someone gave a key result 3 or less out of 10.
    LowConfidence,
    /// The cycle ended: grade it and write down what was learned.
    GradeIt,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct KeyResultView {
    pub id: String,
    pub current: f64,
    /// 0 to 1.
    pub score: f64,
    pub status: Status,
    /// The last one given, 1 to 10.
    pub confidence: Option<u8>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct Assessment {
    pub status: Status,
    /// Average of the key results, 0 to 1.
    pub score: f64,
    /// Score from which it is achieved.
    pub success: f64,
    /// Score it should have by today to end the cycle at `success`.
    pub expected_score: f64,
    /// Score it would end the cycle with at the pace so far.
    pub projected_score: Option<f64>,
    /// Share of the cycle already gone, 0 to 1.
    pub time_gone: f64,
    /// Negative once the cycle ended.
    pub days_left: i64,
    /// In the order of the goal's key results.
    pub key_results: Vec<KeyResultView>,
    /// A week went by without a check-in.
    pub check_in_due: bool,
    pub advice: Vec<Advice>,
}

fn invalid<T>(message: impl Into<String>) -> Result<T> {
    Err(Error::Config(message.into()))
}

fn days_between(a: Date, b: Date) -> i64 {
    a.until(b).map_or(0, |span| span.get_days() as i64)
}

fn average(values: impl Iterator<Item = f64>) -> f64 {
    let (sum, count) = values.fold((0.0, 0), |(sum, count), v| (sum + v, count + 1));
    if count == 0 { 0.0 } else { sum / count as f64 }
}

impl KeyResult {
    fn check(&mut self) -> Result<()> {
        self.title = self.title.trim().to_string();
        self.unit = self.unit.trim().to_string();
        match self.kind {
            Kind::Manual if self.title.is_empty() => return invalid("each key result needs a name"),
            Kind::Manual => {}
            Kind::Paid | Kind::Rate => {
                self.unit = if self.unit.is_empty() { "ARS".into() } else { self.unit.to_uppercase() };
                if self.unit.len() != 3 || !self.unit.bytes().all(|b| b.is_ascii_uppercase()) {
                    return invalid("the currency must be a three-letter code, like ARS or USD");
                }
                if self.kind == Kind::Paid {
                    self.from = 0.0;
                }
                if self.target <= self.from {
                    return invalid("the target must be more than the starting number");
                }
            }
        }
        if !self.target.is_finite() || !self.from.is_finite() || self.target == self.from {
            return invalid("the target must be different from the starting number");
        }
        if self.id.is_empty() {
            self.id = ulid::Ulid::generate().to_string();
        }
        Ok(())
    }
}

impl Goal {
    /// Trims and checks what the user or an assistant wrote.
    fn check(&mut self) -> Result<()> {
        self.title = self.title.trim().to_string();
        self.why = self.why.trim().to_string();
        self.client = self.client.trim().to_string();
        if self.title.is_empty() {
            return invalid("the objective needs a title");
        }
        if self.area.is_some() {
            self.client.clear();
        } else if self.client.is_empty() {
            return invalid("the objective needs a client or an area");
        }
        let earns = self.area.is_none_or(|area| area == Area::Money);
        if !earns && self.key_results.iter().any(|kr| kr.kind != Kind::Manual) {
            return invalid("money is measured only for a client or for the money area");
        }
        if period::parse_date(&self.due)? <= period::parse_date(&self.start)? {
            return invalid("the cycle must end after it starts");
        }
        if self.key_results.is_empty() {
            return invalid("the objective needs at least one key result: a number that proves it was reached");
        }
        if self.key_results.len() > MAX_KEY_RESULTS {
            return invalid(format!("no more than {MAX_KEY_RESULTS} key results: keep the ones that matter most"));
        }
        self.key_results.iter_mut().try_for_each(KeyResult::check)?;
        self.initiatives.retain_mut(|i| {
            i.title = i.title.trim().to_string();
            !i.title.is_empty()
        });
        Ok(())
    }

    /// The client or the area it is about, to show it.
    pub fn about(&self, lang: Lang) -> &str {
        self.area.map_or(self.client.as_str(), |area| area.name(lang))
    }

    fn touch(&mut self) {
        // Always after the version it was made from, whatever the clock says.
        self.updated_ms = crate::now_ms().max(self.updated_ms + 1);
    }

    /// Joins another copy of this goal. The newest one wins, except for
    /// what is only ever added: no check-in or week is lost.
    fn join(&mut self, other: Goal) {
        let key = |g: &Goal| (g.updated_ms, serde_json::to_string(g).unwrap_or_default());
        let (mut new, old) = if key(&other) > key(self) { (other, self.clone()) } else { (self.clone(), other) };
        for entry in old.checkins {
            if !new.checkins.contains(&entry) {
                new.checkins.push(entry);
            }
        }
        new.checkins.sort_by(|a, b| a.date.cmp(&b.date));
        for week in old.history {
            new.record(week);
        }
        *self = new;
    }

    /// Keeps the latest look at each week.
    fn record(&mut self, seen: Snapshot) {
        match self.history.iter_mut().find(|s| s.week == seen.week) {
            Some(have) if have.date <= seen.date => *have = seen,
            Some(_) => {}
            None => {
                self.history.push(seen);
                self.history.sort_by(|a, b| a.week.cmp(&b.week));
            }
        }
    }

    /// The days of the cycle, up to now.
    fn range(&self, now_ms: i64, tz: &TimeZone) -> Range {
        let day = |text: &str, plus: i64| {
            period::parse_date(text).and_then(|d| period::add_days(d, plus)).and_then(|d| period::start_of_day(d, tz))
        };
        let start_ms = day(&self.start, 0).unwrap_or(0);
        // Payments dated today count from midnight, so it ends now.
        Range { start_ms, end_ms: day(&self.due, 1).unwrap_or(now_ms).min(now_ms).max(start_ms) }
    }

    fn current(&self, kr: &KeyResult, usage: Option<&ClientUsage>) -> f64 {
        if let Some(value) = self.closing.as_ref().and_then(|c| c.values.get(&kr.id)) {
            return *value;
        }
        let money = match kr.kind {
            Kind::Manual => {
                let reported = self.checkins.iter().rev().flat_map(|c| &c.updates);
                return reported.filter(|u| u.key_result == kr.id).find_map(|u| u.value).unwrap_or(kr.from);
            }
            Kind::Paid => usage.map(|u| &u.paid),
            Kind::Rate => usage.map(|u| &u.per_hour),
        };
        // Until something is paid, a rate stays where it was.
        money.and_then(|list| list.iter().find(|m| m.currency == kr.unit)).map_or(kr.from, |m| m.amount)
    }

    /// Where it stands. `usage` is what the client took and paid during the
    /// cycle.
    pub fn assess(&self, usage: Option<&ClientUsage>, today: Date) -> Assessment {
        let closed_on = self.closing.as_ref().and_then(|c| period::parse_date(&c.date).ok());
        let today = closed_on.unwrap_or(today);
        let start = period::parse_date(&self.start).unwrap_or(today);
        let due = period::parse_date(&self.due).unwrap_or(today);
        let elapsed = days_between(start, today).max(0);
        let time_gone = (elapsed as f64 / days_between(start, due).max(1) as f64).clamp(0.0, 1.0);
        let days_left = days_between(today, due);
        let success = self.ambition.success();

        let judge = |score: f64, expected: f64, held: bool| {
            if today < start {
                Status::NotStarted
            } else if score >= success - 1e-9 {
                // A rate can still fall before the cycle ends.
                if held && days_left > 0 { Status::OnTrack } else { Status::Reached }
            } else if days_left < 0 {
                Status::Missed
            } else if time_gone < 0.1 || score >= expected * 0.9 {
                // Too soon to call in the first tenth of the cycle.
                Status::OnTrack
            } else if score >= expected * 0.5 {
                Status::Behind
            } else {
                Status::AtRisk
            }
        };

        // A rate does not build up over time: it is there or it is not.
        let held = |kr: &KeyResult| kr.kind == Kind::Rate;
        let expected = |kr: &KeyResult| success * if held(kr) && elapsed > 0 { 1.0 } else { time_gone };
        let key_results: Vec<KeyResultView> = self
            .key_results
            .iter()
            .map(|kr| {
                let current = self.current(kr, usage);
                let score = ((current - kr.from) / (kr.target - kr.from)).clamp(0.0, 1.0);
                let reported = self.checkins.iter().rev().flat_map(|c| &c.updates);
                KeyResultView {
                    id: kr.id.clone(),
                    current,
                    score,
                    status: judge(score, expected(kr), held(kr)),
                    confidence: reported.filter(|u| u.key_result == kr.id).find_map(|u| u.confidence),
                }
            })
            .collect();

        let score = average(key_results.iter().map(|k| k.score));
        let expected_score = average(self.key_results.iter().map(expected));
        let projected_score = (elapsed >= 3).then(|| {
            let end = |(kr, now): (&KeyResult, &KeyResultView)| if held(kr) { now.score } else { (now.score / time_gone).min(1.0) };
            average(self.key_results.iter().zip(&key_results).map(end))
        });

        let active = self.state == State::Active;
        let last_check_in = self.checkins.iter().rev().find_map(|c| period::parse_date(&c.date).ok()).unwrap_or(start).max(start);
        let mut advice = Vec::new();
        if active {
            let mut add = |when: bool, what: Advice| {
                if when {
                    advice.push(what);
                }
            };
            add(days_left < 0, Advice::GradeIt);
            add(self.title.bytes().any(|b| b.is_ascii_digit()), Advice::NumberInObjective);
            add(self.key_results.len() == 1, Advice::FewKeyResults);
            add(self.ambition == Ambition::Aspirational && score >= 1.0 && time_gone < 0.75, Advice::TooEasy);
            add(key_results.iter().any(|k| k.score < success && k.confidence.is_some_and(|c| c <= 3)), Advice::LowConfidence);
        }
        Assessment {
            status: judge(score, expected_score, self.key_results.iter().all(held)),
            score,
            success,
            expected_score,
            projected_score,
            time_gone,
            days_left,
            key_results,
            check_in_due: active && days_left >= 0 && days_between(last_check_in, today) >= CHECK_IN_EVERY,
            advice,
        }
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

    /// The stretch of events needed to say where every goal stands.
    pub fn events_range(&self, now_ms: i64, tz: &TimeZone) -> Range {
        let baseline_start = now_ms - BASELINE_DAYS * DAY_MS;
        let start_ms = self.goals.iter().map(|g| g.range(now_ms, tz).start_ms).fold(baseline_start, i64::min);
        Range { start_ms, end_ms: now_ms }
    }

    pub fn goal_mut(&mut self, id: &str) -> Result<&mut Goal> {
        self.goals.iter_mut().find(|g| g.id == id).ok_or_else(|| Error::Config(format!("there is no objective with id \"{id}\"")))
    }

    fn active_mut(&mut self, id: &str) -> Result<&mut Goal> {
        let goal = self.goal_mut(id)?;
        if goal.state != State::Active {
            return invalid("the objective is closed: open it again to change it");
        }
        Ok(goal)
    }

    /// Adds a goal, or replaces what the user edits of an existing one: its
    /// check-ins and state have their own functions. Returns its id.
    pub fn put(&mut self, mut goal: Goal) -> Result<String> {
        goal.check()?;
        goal.state = State::Active;
        goal.closing = None;
        if goal.id.is_empty() {
            goal.id = ulid::Ulid::generate().to_string();
            goal.checkins.clear();
            goal.history.clear();
            goal.touch();
            let id = goal.id.clone();
            self.goals.push(goal);
            return Ok(id);
        }
        let current = self.active_mut(&goal.id)?;
        goal.checkins = std::mem::take(&mut current.checkins);
        goal.history = std::mem::take(&mut current.history);
        goal.updated_ms = current.updated_ms;
        goal.touch();
        let id = goal.id.clone();
        *current = goal;
        Ok(id)
    }

    pub fn check_in(&mut self, id: &str, mut entry: CheckIn) -> Result<()> {
        let goal = self.active_mut(id)?;
        entry.note = entry.note.trim().to_string();
        entry.next_step = entry.next_step.trim().to_string();
        entry.updates.retain(|u| u.value.is_some() || u.confidence.is_some());
        for update in &entry.updates {
            let Some(kr) = goal.key_results.iter().find(|kr| kr.id == update.key_result) else {
                return invalid(format!("the objective has no key result with id \"{}\"", update.key_result));
            };
            if update.value.is_some() && kr.kind != Kind::Manual {
                return invalid("that key result is measured automatically: it takes no number");
            }
            if update.value.is_some_and(|v| !v.is_finite()) {
                return invalid("the number is not valid");
            }
            if update.confidence.is_some_and(|c| !(1..=10).contains(&c)) {
                return invalid("the confidence goes from 1 to 10");
            }
        }
        if entry.note.is_empty() && entry.next_step.is_empty() && entry.updates.is_empty() {
            return invalid("the check-in is empty");
        }
        goal.checkins.push(entry);
        goal.touch();
        Ok(())
    }

    pub fn set_initiative(&mut self, id: &str, index: usize, done_on: Option<String>) -> Result<()> {
        let goal = self.active_mut(id)?;
        let Some(initiative) = goal.initiatives.get_mut(index) else {
            return invalid(format!("the objective has no initiative number {index}"));
        };
        // Marking twice keeps the day it was really finished.
        if done_on.is_none() || initiative.done_on.is_none() {
            initiative.done_on = done_on;
        }
        goal.touch();
        Ok(())
    }

    pub fn reopen(&mut self, id: &str) -> Result<()> {
        let goal = self.goal_mut(id)?;
        goal.state = State::Active;
        goal.closing = None;
        goal.touch();
        Ok(())
    }

    pub fn delete(&mut self, id: &str) {
        if let Some(goal) = self.goals.iter().find(|g| g.id == id) {
            self.deleted.insert(id.to_string(), crate::now_ms().max(goal.updated_ms + 1));
        }
        self.goals.retain(|g| g.id != id);
    }

    /// Saves the plan of a year, `YYYY`.
    pub fn put_year(&mut self, year: &str, mut plan: Year) -> Result<()> {
        if year.len() != 4 || !year.bytes().all(|b| b.is_ascii_digit()) {
            return invalid("the year is not valid");
        }
        plan.check()?;
        plan.updated_ms = crate::now_ms().max(self.years.get(year).map_or(0, |y| y.updated_ms + 1));
        self.years.insert(year.to_string(), plan);
        Ok(())
    }

    /// Joins another copy of the plans: the newest of each year wins.
    pub fn merge_years(&mut self, years: BTreeMap<String, Year>) {
        let key = |y: &Year| (y.updated_ms, serde_json::to_string(y).unwrap_or_default());
        for (year, plan) in years {
            if self.years.get(&year).is_none_or(|have| key(&plan) > key(have)) {
                self.years.insert(year, plan);
            }
        }
    }

    /// Joins another copy of the goals. The order in which copies meet does
    /// not matter: they all end up equal.
    pub fn merge(&mut self, goals: Vec<Goal>, deleted: BTreeMap<String, i64>) {
        for (id, at) in deleted {
            let have = self.deleted.entry(id).or_insert(at);
            *have = at.max(*have);
        }
        for goal in goals.into_iter().filter(|g| !g.id.is_empty()) {
            match self.goals.iter_mut().find(|g| g.id == goal.id) {
                Some(have) => have.join(goal),
                None => self.goals.push(goal),
            }
        }
        // An id is never used again, so what was deleted stays deleted.
        let deleted = &self.deleted;
        self.goals.retain(|g| !deleted.contains_key(&g.id));
        // Ids carry when they were made.
        self.goals.sort_by(|a, b| a.id.cmp(&b.id));
    }

    /// Ends an objective: graded (`Done`) or dropped, keeping where its key
    /// results stood and what was learned.
    pub fn close(&mut self, view: &Overview, id: &str, state: State, learned: &str) -> Result<()> {
        if state == State::Active {
            return invalid("an objective is closed as done or dropped");
        }
        let goal = self.active_mut(id)?;
        let standing = view.goals.iter().find(|g| g.goal.id == id).into_iter().flat_map(|g| &g.assessment.key_results);
        goal.closing = Some(Closing {
            date: view.today.clone(),
            learned: learned.trim().to_string(),
            values: standing.map(|k| (k.id.clone(), k.current)).collect(),
        });
        goal.state = state;
        goal.touch();
        Ok(())
    }

    /// Records where each open goal stands this week.
    fn snapshot(&mut self, view: &Overview) -> Result<()> {
        let today = period::parse_date(&view.today)?;
        let monday = period::add_days(today, -(today.weekday().to_monday_zero_offset() as i64))?;
        for seen in &view.goals {
            let a = &seen.assessment;
            if seen.goal.state != State::Active || a.status == Status::NotStarted || a.days_left < 0 {
                continue;
            }
            if let Some(goal) = self.goals.iter_mut().find(|g| g.id == seen.goal.id) {
                goal.record(Snapshot { week: monday.to_string(), date: view.today.clone(), score: a.score });
            }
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
            goal.touch();
        }
        if let Some(moved) = self.repos.remove(from) {
            self.repos.entry(to.to_string()).or_default().extend(moved);
        }
    }
}

/// See [`Book::close`].
pub fn close(store: &Store, id: &str, state: State, learned: &str, now_ms: i64, tz: &TimeZone) -> Result<()> {
    let view = overview(store, now_ms, tz)?;
    let mut book = Book::load(store)?;
    book.close(&view, id, state, learned)?;
    book.save(store)
}

/// Records this week's standing of every open goal, and returns what the
/// web panel needs to know of this computer.
pub fn track(store: &Store, now_ms: i64, tz: &TimeZone) -> Result<Shared> {
    if Book::load(store)? == Book::default() {
        return Ok(Shared::default());
    }
    let view = overview(store, now_ms, tz)?;
    // Loaded again: reading the repositories takes a moment.
    let mut book = Book::load(store)?;
    let before = book.clone();
    book.snapshot(&view)?;
    if book != before {
        book.save(store)?;
    }
    let activity = view.goals.into_iter().filter_map(|g| Some((g.goal.id, g.activity?))).collect();
    Ok(Shared { goals: book.goals, deleted: book.deleted, years: book.years, activity, assistants: false })
}

/// Takes in what the web panel answered.
pub fn receive(store: &Store, shared: Shared) -> Result<()> {
    let mut book = Book::load(store)?;
    let before = book.clone();
    book.merge(shared.goals, shared.deleted);
    book.merge_years(shared.years);
    if book != before {
        book.save(store)?;
    }
    Ok(())
}

/// The year being planned: from November on, the next one.
pub fn plan_year(today: Date) -> String {
    (today.year() + i16::from(today.month() >= 11)).to_string()
}

/// First and last day of the quarter `today` is in, or of one `ahead`.
pub fn quarter(today: Date, ahead: i32) -> Cycle {
    let first = |index: i32| {
        Date::new((index.div_euclid(4)) as i16, (index.rem_euclid(4) * 3 + 1) as i8, 1).unwrap_or(today)
    };
    let index = today.year() as i32 * 4 + (today.month() as i32 - 1) / 3 + ahead;
    let end = period::add_days(first(index + 1), -1).unwrap_or(today);
    Cycle { start: first(index).to_string(), due: end.to_string() }
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct Cycle {
    pub start: String,
    pub due: String,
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

/// Movement in the client's repositories during the cycle.
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
#[serde(default)]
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
    /// Hours for the client during the cycle.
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
    /// The current quarter and the next one.
    pub quarters: [Cycle; 2],
    pub goals: Vec<GoalView>,
    pub clients: Vec<ClientView>,
    /// All the clients together in the last `BASELINE_DAYS` days.
    pub baseline: ClientUsage,
    pub years: BTreeMap<String, Year>,
}

/// All the clients together: the money area. Hours of their own projects
/// are not hours sold.
fn together(report: &ClientReport) -> ClientUsage {
    let ms: i64 = report.clients.iter().filter(|c| !c.own).map(|c| c.ms).sum();
    let mut paid: BTreeMap<&str, f64> = BTreeMap::new();
    for money in report.clients.iter().flat_map(|c| &c.paid) {
        *paid.entry(money.currency.as_str()).or_default() += money.amount;
    }
    let list = |by: f64| paid.iter().map(|(c, amount)| Money { currency: c.to_string(), amount: amount / by }).collect();
    let hours = ms as f64 / 3_600_000.0;
    ClientUsage { name: String::new(), own: false, ms, paid: list(1.0), per_hour: if hours > 0.0 { list(hours) } else { Vec::new() } }
}

/// Every goal with where it stands today.
pub fn overview(store: &Store, now_ms: i64, tz: &TimeZone) -> Result<Overview> {
    let book = Book::load(store)?;
    let clients = Settings::load(store)?.clients;
    let events = store.events_between(book.events_range(now_ms, tz))?;
    Ok(assess_all(&book, &clients, &events, now_ms, tz))
}

/// Same, from the book, the clients and the events of
/// [`Book::events_range`], wherever they are kept.
pub fn assess_all(book: &Book, clients: &[Client], events: &[Event], now_ms: i64, tz: &TimeZone) -> Overview {
    let today = period::date_of(now_ms, tz);
    let baseline_start = now_ms - BASELINE_DAYS * DAY_MS;
    let baseline = Range { start_ms: baseline_start, end_ms: now_ms };
    let ranges: Vec<Range> = book.goals.iter().map(|g| g.range(now_ms, tz)).collect();
    let mut reports: BTreeMap<(i64, i64), client::ClientReport> = BTreeMap::new();
    for range in ranges.iter().chain([&baseline]) {
        reports.entry((range.start_ms, range.end_ms)).or_insert_with(|| client::report(events, *range, clients, tz));
    }
    let usage = |range: &Range, name: &str| reports[&(range.start_ms, range.end_ms)].clients.iter().find(|c| c.name == name);

    // Each repository is read once, from its client's earliest goal.
    let mut errors: BTreeMap<&str, String> = BTreeMap::new();
    let mut commits: BTreeMap<&str, Vec<Commit>> = BTreeMap::new();
    for (name, paths) in &book.repos {
        let since = book.goals.iter().filter(|g| g.client == *name).map(|g| g.range(now_ms, tz).start_ms).min().unwrap_or(baseline_start);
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
        .zip(&ranges)
        .map(|(goal, range)| {
            let used = match goal.area {
                Some(Area::Money) => Some(together(&reports[&(range.start_ms, range.end_ms)])),
                Some(_) => None,
                None => usage(range, &goal.client).cloned(),
            };
            let used = used.as_ref();
            let in_cycle = |c: &&Commit| (range.start_ms..=range.end_ms).contains(&c.at_ms);
            let own: Option<Vec<Commit>> =
                commits.get(goal.client.as_str()).map(|list| list.iter().filter(in_cycle).cloned().collect());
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
            baseline: usage(&baseline, &c.name).cloned(),
        })
        .collect();
    let quarters = [quarter(today, 0), quarter(today, 1)];
    Overview { today: today.to_string(), baseline_days: BASELINE_DAYS, quarters, goals, clients, baseline: together(&reports[&(baseline.start_ms, baseline.end_ms)]), years: book.years.clone() }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::client::Payment;

    fn date(text: &str) -> Date {
        period::parse_date(text).unwrap()
    }

    fn kr(kind: Kind, from: f64, target: f64) -> KeyResult {
        KeyResult { id: format!("{kind:?}"), title: "Result".into(), kind, unit: "USD".into(), from, target }
    }

    /// Ten days long, so a day is a tenth.
    fn goal(ambition: Ambition, key_results: Vec<KeyResult>) -> Goal {
        Goal {
            client: "Acme".into(),
            title: "Launch".into(),
            start: "2026-11-01".into(),
            due: "2026-11-11".into(),
            ambition,
            key_results,
            ..Goal::default()
        }
    }

    fn manual(from: f64, target: f64) -> Goal {
        goal(Ambition::Committed, vec![kr(Kind::Manual, from, target)])
    }

    fn update(value: Option<f64>, confidence: Option<u8>) -> CheckIn {
        CheckIn {
            date: "2026-11-02".into(),
            updates: vec![Update { key_result: "Manual".into(), value, confidence }],
            ..CheckIn::default()
        }
    }

    fn paid(amount: f64) -> ClientUsage {
        let money = |amount| vec![Money { currency: "USD".into(), amount }];
        ClientUsage { name: "Acme".into(), own: false, ms: 10 * 3_600_000, paid: money(amount), per_hour: money(amount / 10.0) }
    }

    #[test]
    fn status_compares_the_score_with_the_time_gone() {
        let g = goal(Ambition::Committed, vec![kr(Kind::Paid, 0.0, 1000.0)]);
        let at = |amount: f64, day: &str| g.assess(Some(&paid(amount)), date(day)).status;
        assert_eq!(at(0.0, "2026-10-30"), Status::NotStarted);
        assert_eq!(at(0.0, "2026-11-01"), Status::OnTrack);
        assert_eq!(at(450.0, "2026-11-06"), Status::OnTrack);
        assert_eq!(at(300.0, "2026-11-06"), Status::Behind);
        assert_eq!(at(100.0, "2026-11-06"), Status::AtRisk);
        assert_eq!(at(1000.0, "2026-11-06"), Status::Reached);
        assert_eq!(at(900.0, "2026-11-12"), Status::Missed);

        let a = g.assess(Some(&paid(250.0)), date("2026-11-06"));
        assert_eq!((a.score, a.expected_score, a.time_gone, a.days_left), (0.25, 0.5, 0.5, 5));
        assert_eq!(a.projected_score, Some(0.5));
        // Another currency is not added up.
        let mut other = paid(1000.0);
        other.paid[0].currency = "ARS".into();
        assert_eq!(g.assess(Some(&other), date("2026-11-06")).score, 0.0);
    }

    #[test]
    fn an_aspirational_objective_succeeds_at_seven_tenths() {
        let g = goal(Ambition::Aspirational, vec![kr(Kind::Paid, 0.0, 1000.0)]);
        let at = |amount: f64, day: &str| g.assess(Some(&paid(amount)), date(day));
        assert_eq!(at(700.0, "2026-11-12").status, Status::Reached);
        assert_eq!(at(690.0, "2026-11-12").status, Status::Missed);
        // Half of the time asks for half of 0.7.
        assert_eq!(at(350.0, "2026-11-06").status, Status::OnTrack);
        assert!(at(1000.0, "2026-11-04").advice.contains(&Advice::TooEasy));
        assert!(at(100.0, "2026-11-12").advice.contains(&Advice::GradeIt));
    }

    #[test]
    fn the_objective_is_the_average_of_its_key_results() {
        let mut book = Book::default();
        let id = book.put(goal(Ambition::Committed, vec![kr(Kind::Paid, 0.0, 1000.0), kr(Kind::Manual, 8.0, 2.0)])).unwrap();
        // The second one goes down from 8 to 2: 5 is halfway.
        book.check_in(&id, update(Some(5.0), Some(3))).unwrap();
        book.check_in(&id, CheckIn { note: "no number today".into(), ..CheckIn::default() }).unwrap();
        let a = book.goals[0].assess(Some(&paid(1000.0)), date("2026-11-06"));
        assert_eq!((a.score, a.key_results[0].score, a.key_results[1].score), (0.75, 1.0, 0.5));
        assert_eq!((a.key_results[1].current, a.key_results[1].confidence), (5.0, Some(3)));
        assert_eq!(a.advice, [Advice::LowConfidence]);
    }

    #[test]
    fn a_rate_is_held_and_counts_from_where_it_was() {
        let g = goal(Ambition::Committed, vec![kr(Kind::Rate, 30.0, 50.0)]);
        let a = g.assess(Some(&paid(500.0)), date("2026-11-04"));
        assert_eq!((a.status, a.score, a.projected_score), (Status::OnTrack, 1.0, Some(1.0)));
        // Earning what they already earned is no progress.
        assert_eq!(g.assess(Some(&paid(300.0)), date("2026-11-04")).score, 0.0);
        assert_eq!(g.assess(None, date("2026-11-04")).score, 0.0);
        assert_eq!(g.assess(Some(&paid(420.0)), date("2026-11-03")).status, Status::Behind);
        assert_eq!(g.assess(Some(&paid(500.0)), date("2026-11-11")).status, Status::Reached);
    }

    #[test]
    fn a_check_in_is_due_every_week() {
        let mut book = Book::default();
        let id = book.put(Goal { due: "2026-12-31".into(), ..manual(0.0, 10.0) }).unwrap();
        let due = |book: &Book, day: &str| book.goals[0].assess(None, date(day)).check_in_due;
        assert!(!due(&book, "2026-11-07") && due(&book, "2026-11-08"));
        book.check_in(&id, update(Some(1.0), None)).unwrap();
        assert!(!due(&book, "2026-11-08") && due(&book, "2026-11-09"));
        assert!(!due(&book, "2027-01-01"));
    }

    #[test]
    fn initiatives_do_not_score() {
        let mut book = Book::default();
        let initiatives = vec![Initiative { title: "a".into(), done_on: None }, Initiative { title: " ".into(), done_on: None }];
        let id = book.put(Goal { initiatives, ..manual(0.0, 10.0) }).unwrap();
        book.set_initiative(&id, 0, Some("2026-11-02".into())).unwrap();
        book.set_initiative(&id, 0, Some("2026-11-05".into())).unwrap();
        assert_eq!(book.goals[0].initiatives[0].done_on.as_deref(), Some("2026-11-02"));
        assert_eq!(book.goals[0].assess(None, date("2026-11-06")).score, 0.0);
        assert!(book.set_initiative(&id, 1, None).is_err());
    }

    #[test]
    fn editing_keeps_the_history() {
        let mut book = Book::default();
        let id = book.put(manual(0.0, 10.0)).unwrap();
        book.check_in(&id, update(Some(4.0), None)).unwrap();
        book.put(Goal { id: id.clone(), title: " Bigger ".into(), ..manual(0.0, 20.0) }).unwrap();
        assert_eq!((book.goals.len(), book.goals[0].title.as_str()), (1, "Bigger"));
        assert_eq!(book.goals[0].assess(None, date("2026-11-06")).score, 0.2);

        assert!(book.put(Goal { due: "2026-11-01".into(), ..manual(0.0, 1.0) }).is_err());
        assert!(book.put(Goal { title: " ".into(), ..manual(0.0, 1.0) }).is_err());
        assert!(book.put(goal(Ambition::Committed, vec![])).is_err());
        assert!(book.put(goal(Ambition::Committed, vec![kr(Kind::Manual, 0.0, 1.0); 6])).is_err());
        assert!(book.put(goal(Ambition::Committed, vec![kr(Kind::Paid, 0.0, 0.0)])).is_err());
        assert!(book.put(Goal { id: "nope".into(), ..manual(0.0, 1.0) }).is_err());
        assert!(book.check_in(&id, CheckIn::default()).is_err());
        assert!(book.check_in(&id, update(None, None)).is_err());
        assert!(book.check_in(&id, update(None, Some(11))).is_err());
        let other = vec![Update { key_result: "x".into(), value: Some(1.0), confidence: None }];
        assert!(book.check_in(&id, CheckIn { updates: other, ..CheckIn::default() }).is_err());
    }

    #[test]
    fn copies_of_the_goals_end_up_equal() {
        let mut computer = Book::default();
        let a = computer.put(manual(0.0, 10.0)).unwrap();
        let b = computer.put(manual(0.0, 10.0)).unwrap();
        let mut web = Book::default();
        web.merge(computer.goals.clone(), computer.deleted.clone());
        assert_eq!(web.goals.len(), 2);

        // Each side checks in without knowing of the other, one is edited
        // on the web and the other deleted on the computer.
        computer.check_in(&a, update(Some(3.0), None)).unwrap();
        web.check_in(&a, CheckIn { date: "2026-11-03".into(), ..update(Some(5.0), None) }).unwrap();
        web.put(Goal { id: a.clone(), title: "Bigger".into(), ..manual(0.0, 10.0) }).unwrap();
        computer.delete(&b);
        web.check_in(&b, update(Some(1.0), None)).unwrap();

        let old = computer.clone();
        computer.merge(web.goals.clone(), web.deleted.clone());
        web.merge(old.goals, old.deleted);
        assert_eq!((&computer.goals, &computer.deleted), (&web.goals, &web.deleted));
        assert_eq!((web.goals.len(), web.goals[0].title.as_str(), web.goals[0].checkins.len()), (1, "Bigger", 2));
        assert_eq!(web.goals[0].assess(None, date("2026-11-06")).score, 0.5);
        let again = web.clone();
        web.merge(computer.goals, computer.deleted);
        assert_eq!(web, again);
    }

    #[test]
    fn goals_of_an_area_of_life() {
        let mut book = Book::default();
        let about = |area, kind| Goal { client: String::new(), area: Some(area), ..goal(Ambition::Committed, vec![kr(kind, 0.0, 1000.0)]) };
        assert!(book.put(Goal { client: String::new(), ..manual(0.0, 1.0) }).is_err());
        assert!(book.put(about(Area::Spiritual, Kind::Paid)).is_err());
        book.put(about(Area::Spiritual, Kind::Manual)).unwrap();
        book.put(Goal { client: "Acme".into(), ..about(Area::Money, Kind::Paid) }).unwrap();
        assert_eq!((book.goals[1].client.as_str(), book.goals[1].about(Lang::Es)), ("", "Económica"));

        // What every client paid adds up for the money area alone.
        let client = |name: &str, amount| Client {
            name: name.into(),
            payments: vec![Payment { date: "2026-11-02".into(), amount, currency: "USD".into(), note: String::new() }],
            ..Client::default()
        };
        let now = 1_795_132_800_000;
        let view = assess_all(&book, &[client("Acme", 100.0), client("Lumen", 150.0)], &[], now, &TimeZone::UTC);
        let current = |i: usize| view.goals[i].assessment.key_results[0].current;
        assert_eq!((current(0), current(1), view.baseline.paid[0].amount), (0.0, 250.0, 250.0));
    }

    #[test]
    fn the_newest_plan_of_a_year_wins() {
        let plan = |vision: &str| Year { vision: vision.into(), thanks: vec![Thanks::default()], ..Year::default() };
        let mut computer = Book::default();
        computer.put_year("2027", plan("a house")).unwrap();
        assert!(computer.years["2027"].thanks.is_empty());
        assert!(computer.put_year("next", plan("")).is_err());
        assert!(computer.put_year("2027", plan(&"x".repeat(200_000))).is_err());
        let mut web = Book::default();
        web.merge_years(computer.years.clone());
        web.put_year("2027", plan("a house by the sea")).unwrap();
        web.merge_years(computer.years.clone());
        computer.merge_years(web.years.clone());
        assert_eq!((computer.years["2027"].vision.as_str(), &computer.years), ("a house by the sea", &web.years));
    }

    #[test]
    fn each_week_is_recorded_on_its_own() {
        let store = Store::open_in_memory().unwrap();
        assert_eq!(track(&store, 0, &TimeZone::UTC).unwrap(), Shared::default());
        let mut book = Book::default();
        let id = book.put(Goal { due: "2026-12-31".into(), ..manual(0.0, 10.0) }).unwrap();
        book.check_in(&id, update(Some(2.0), None)).unwrap();
        book.save(&store).unwrap();
        // Friday 20, Sunday 22 and Monday 23 of November 2026.
        let friday = 1_795_132_800_000;
        track(&store, friday, &TimeZone::UTC).unwrap();
        let stamp = Book::load(&store).unwrap().goals[0].updated_ms;
        book.check_in(&id, update(Some(4.0), None)).unwrap();
        book.save(&store).unwrap();
        track(&store, friday + 2 * DAY_MS, &TimeZone::UTC).unwrap();
        let shared = track(&store, friday + 3 * DAY_MS, &TimeZone::UTC).unwrap();
        let weeks: Vec<_> = shared.goals[0].history.iter().map(|s| (s.week.as_str(), s.date.as_str(), s.score)).collect();
        assert_eq!(weeks, [("2026-11-16", "2026-11-22", 0.4), ("2026-11-23", "2026-11-23", 0.4)]);
        // Looking is not changing: it does not win over an edit made elsewhere.
        assert!(stamp > 0 && stamp <= shared.goals[0].updated_ms);
    }

    #[test]
    fn quarters_cross_the_year() {
        let cycle = |start: &str, due: &str| Cycle { start: start.into(), due: due.into() };
        assert_eq!(quarter(date("2026-12-24"), 0), cycle("2026-10-01", "2026-12-31"));
        assert_eq!(quarter(date("2026-12-24"), 1), cycle("2027-01-01", "2027-03-31"));
        assert_eq!(quarter(date("2026-04-01"), 0), cycle("2026-04-01", "2026-06-30"));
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
        book.put(Goal { start: "2026-11-19".into(), due: "2026-11-29".into(), ..goal(Ambition::Committed, vec![kr(Kind::Paid, 0.0, 1000.0)]) }).unwrap();
        book.repos.insert("Acme".into(), vec!["/does/not/exist".into()]);
        book.save(&store).unwrap();

        let view = overview(&store, day + 12 * hour, &TimeZone::UTC).unwrap();
        // Only what was paid during the cycle counts for it.
        assert_eq!(view.goals[0].assessment.key_results[0].current, 100.0);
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

        // A grade does not change with what is recorded later.
        let id = book.goals[0].id.clone();
        let now = day + 12 * hour;
        close(&store, &id, State::Done, " Charge first ", now, &TimeZone::UTC).unwrap();
        assert!(close(&store, &id, State::Done, "", now, &TimeZone::UTC).is_err());
        settings.clients[0].payments[0].amount = 900.0;
        settings.save(&store).unwrap();
        let closed = &overview(&store, now, &TimeZone::UTC).unwrap().goals[0];
        assert_eq!((closed.assessment.score, closed.goal.closing.as_ref().unwrap().learned.as_str()), (0.1, "Charge first"));
        let mut book = Book::load(&store).unwrap();
        assert!(book.check_in(&id, CheckIn { note: "late".into(), ..CheckIn::default() }).is_err());
        book.reopen(&id).unwrap();
        book.save(&store).unwrap();
        assert_eq!(overview(&store, now, &TimeZone::UTC).unwrap().goals[0].assessment.score, 0.9);

        // Once the cycle ends, later payments are not part of it.
        settings.clients[0].payments[0].date = "2026-11-30".into();
        settings.save(&store).unwrap();
        assert_eq!(overview(&store, day + 20 * 24 * hour, &TimeZone::UTC).unwrap().goals[0].assessment.score, 0.0);
    }
}
