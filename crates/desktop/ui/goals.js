// Goals per client: the card of the dashboard and its dialog. Loaded after
// app.js, whose helpers it uses ($, esc, t, TEXT, state, invoke...).

Object.assign(TEXT.en, {
  goalsTitle: "Client goals", goalNew: "New goal",
  goalsEmpty: "Set an ambitious goal for a client, with a number and a date. Tu Hora Vale compares where you are with where you should be by today, and reads the commits of the project's repository to show what is moving.",
  goalsNeedClient: "Goals belong to a client. Add your clients first.",
  goalStatus: { reached: "Reached", on_track: "On track", behind: "Behind", at_risk: "At risk", overdue: "Overdue", unmeasured: "Not measured" },
  goalState: { done: "Done", dropped: "Dropped" },
  daysLeft: (n) => (n > 1 ? `${n} days left` : n === 1 ? "1 day left" : n === 0 ? "due today" : `${-n} ${n === -1 ? "day" : "days"} late`),
  projected: (date) => `at this pace you get there on ${date}`,
  noPace: "nothing has moved it yet",
  timeGone: (p) => `${p}% of the time gone`,
  stepsDone: (a, b) => `${a} of ${b} steps`,
  commitsWeek: (n) => (n === 1 ? "1 commit this week" : `${n} commits this week`),
  lastCommit: (days) => (days <= 0 ? "last one today" : days === 1 ? "last one yesterday" : `last one ${days} days ago`),
  noCommits: "no commits since it started", noRepo: "no repository linked",
  closedGoals: (n) => `Closed (${n})`,
  goalField: "What do you want to reach?", goalFieldHint: "Double the online sales",
  goalOutcome: "What will be true when you get there?", goalOutcomeHint: "The store sells on its own and the client renews for a year",
  goalStart: "Counted from", goalDue: "Reach it by",
  goalMeasure: "How is it measured?",
  measureKinds: { paid: "Money this client pays me", rate: "What I earn per hour with this client", hours: "Hours worked for this client", manual: "Another number (sales, users…)", none: "Only by steps" },
  currency: "Currency", unit: "What is counted", unitHint: "sales per month", from: "Today it is", target: "Target",
  baselineBuild: (now, days, pace) => `Last ${days} days: ${now}. At that pace you would reach ${pace} by the date.`,
  baselineRate: (now, days) => `Last ${days} days: ${now} per hour.`,
  baselineNone: (days) => `Nothing recorded for this client in the last ${days} days.`,
  aimHigh: (value) => `Aim high: ${value}`,
  goalSteps: "Steps, one per line", goalStepsHint: "New checkout live\nFirst campaign\n100 orders",
  goalSave: "Save goal", goalEdit: "Edit", cancel: "Cancel",
  stepsTitle: "Steps", checkinsTitle: "How it is going",
  checkinHint: "What moved, what did not?", checkinValue: "Number today", checkinSave: "Save",
  byAssistant: "assistant", nextStep: "Next step",
  reposTitle: (client) => `Repositories of ${client}`,
  reposNote: "Only the dates and titles of commits are read, on this computer. If you connect an AI assistant, it can read them too, to tell you whether the work leads to the goal.",
  repoLink: "Link a folder…", askTitle: "Ask your assistant",
  askText: (title, client) => `Review my goal "${title}" (${client}) in Tu Hora Vale: read its evidence and the commits, tell me honestly whether we are getting to what I am after and what would move it most, and save the review.`,
  markDone: "Mark as reached", drop: "Drop it", reopen: "Open again", del: "Delete", delSure: "Delete for good?",
});
Object.assign(TEXT.es, {
  goalsTitle: "Objetivos por cliente", goalNew: "Nuevo objetivo",
  goalsEmpty: "Poné un objetivo ambicioso para un cliente, con un número y una fecha. Tu Hora Vale compara dónde estás con dónde deberías estar hoy, y lee los commits del repositorio del proyecto para mostrarte qué se está moviendo.",
  goalsNeedClient: "Los objetivos son de un cliente. Primero agregá tus clientes.",
  goalStatus: { reached: "Cumplido", on_track: "En ritmo", behind: "Atrasado", at_risk: "En riesgo", overdue: "Vencido", unmeasured: "Sin medir" },
  goalState: { done: "Cumplido", dropped: "Abandonado" },
  daysLeft: (n) => (n > 1 ? `faltan ${n} días` : n === 1 ? "falta 1 día" : n === 0 ? "vence hoy" : `venció hace ${-n} ${n === -1 ? "día" : "días"}`),
  projected: (date) => `a este ritmo llegás el ${date}`,
  noPace: "todavía nada lo movió",
  timeGone: (p) => `pasó el ${p}% del tiempo`,
  stepsDone: (a, b) => `${a} de ${b} pasos`,
  commitsWeek: (n) => (n === 1 ? "1 commit esta semana" : `${n} commits esta semana`),
  lastCommit: (days) => (days <= 0 ? "el último hoy" : days === 1 ? "el último ayer" : `el último hace ${days} días`),
  noCommits: "sin commits desde que empezó", noRepo: "sin repositorio conectado",
  closedGoals: (n) => `Cerrados (${n})`,
  goalField: "¿Qué querés lograr?", goalFieldHint: "Duplicar las ventas online",
  goalOutcome: "¿Qué va a ser verdad cuando llegues?", goalOutcomeHint: "La tienda vende sola y el cliente renueva por un año",
  goalStart: "Se cuenta desde", goalDue: "Lograrlo para el",
  goalMeasure: "¿Cómo se mide?",
  measureKinds: { paid: "Lo que me paga este cliente", rate: "Lo que gano por hora con este cliente", hours: "Horas trabajadas para este cliente", manual: "Otro número (ventas, usuarios…)", none: "Solo por pasos" },
  currency: "Moneda", unit: "Qué se cuenta", unitHint: "ventas por mes", from: "Hoy está en", target: "Meta",
  baselineBuild: (now, days, pace) => `Últimos ${days} días: ${now}. A ese ritmo llegarías a ${pace} para esa fecha.`,
  baselineRate: (now, days) => `Últimos ${days} días: ${now} por hora.`,
  baselineNone: (days) => `No hay nada registrado de este cliente en los últimos ${days} días.`,
  aimHigh: (value) => `Apuntar alto: ${value}`,
  goalSteps: "Pasos, uno por línea", goalStepsHint: "Checkout nuevo en producción\nPrimera campaña\n100 pedidos",
  goalSave: "Guardar objetivo", goalEdit: "Editar", cancel: "Cancelar",
  stepsTitle: "Pasos", checkinsTitle: "Cómo viene",
  checkinHint: "¿Qué avanzó y qué no?", checkinValue: "Número de hoy", checkinSave: "Anotar",
  byAssistant: "asistente", nextStep: "Próximo paso",
  reposTitle: (client) => `Repositorios de ${client}`,
  reposNote: "Solo se leen las fechas y los títulos de los commits, en esta computadora. Si conectás un asistente de IA, también los puede leer, para decirte si el trabajo lleva al objetivo.",
  repoLink: "Conectar una carpeta…", askTitle: "Preguntale a tu asistente",
  askText: (title, client) => `Revisá mi objetivo "${title}" (${client}) en Tu Hora Vale: leé la evidencia y los commits, decime con honestidad si estamos llegando a lo que busco y qué lo movería más, y guardá la revisión.`,
  markDone: "Marcar como cumplido", drop: "Abandonar", reopen: "Reabrir", del: "Borrar", delSure: "¿Borrar para siempre?",
});

const goalDialog = $("goal-dialog");
// What the dialog shows: `id` of a goal (null for a new one) and whether
// its form is open.
const goalView = { id: null, editing: false };
const DAY = 86400000;
const GOALS_EVERY = 5 * 60000; // reading repositories is not for every refresh
let goalsLoadedAt = 0;
let goalsLang = "";

const number = (n) => new Intl.NumberFormat(state.data.lang, { maximumFractionDigits: 1 }).format(n);
const niceDate = (day) => new Date(`${day}T12:00:00`).toLocaleDateString(state.data.lang, { day: "numeric", month: "short", year: "numeric" });
const addDays = (day, n) => new Date(new Date(`${day}T12:00:00Z`).getTime() + n * DAY).toISOString().slice(0, 10);
const findGoal = () => state.goals && state.goals.goals.find((g) => g.id === goalView.id);

function amount(measure, value) {
  if (measure.kind === "paid" || measure.kind === "rate") return money([{ currency: measure.unit, amount: value }]);
  if (measure.kind === "hours") return `${number(value)} h`;
  return `${number(value)}${measure.unit ? ` ${measure.unit}` : ""}`;
}

async function loadGoals(force) {
  const fresh = Date.now() - goalsLoadedAt < GOALS_EVERY && goalsLang === state.data.lang;
  if (!force && fresh) return;
  goalsLoadedAt = Date.now();
  goalsLang = state.data.lang;
  try {
    renderGoals(await invoke("get_goals", {}));
  } catch (problem) {
    $("goals-body").innerHTML = `<p class="hint">${esc(String(problem))}</p>`;
  }
}

function pill(goal) {
  const closed = goal.state !== "active";
  const text = closed ? t.goalState[goal.state] : t.goalStatus[goal.assessment.status];
  return `<span class="goal-pill" data-status="${closed ? goal.state : goal.assessment.status}">${esc(text)}</span>`;
}

// The bar, with a mark where progress should be by today.
function goalBar(goal) {
  const a = goal.assessment;
  if (a.progress === null) return "";
  const mark = goal.state === "active" && !(goal.measure && goal.measure.kind === "rate") && a.expected > 0 && a.expected < 1
    ? `<i style="left:${(a.expected * 100).toFixed(1)}%" title="${esc(t.timeGone(Math.round(a.expected * 100)))}"></i>` : "";
  return `<div class="goal-bar" data-status="${a.status}"><div style="width:${(a.progress * 100).toFixed(1)}%"></div>${mark}</div>`;
}

function goalNumbers(goal) {
  const a = goal.assessment;
  // "131 / 200 sales": the unit of a manual number is said once.
  if (goal.measure) return `<b>${esc(goal.measure.kind === "manual" ? number(a.current) : amount(goal.measure, a.current))}</b> / ${esc(amount(goal.measure, goal.measure.target))}`;
  if (goal.milestones.length) return `<b>${esc(t.stepsDone(goal.milestones.filter((m) => m.done_on).length, goal.milestones.length))}</b>`;
  return "";
}

function goalPace(goal) {
  const a = goal.assessment;
  const parts = [t.daysLeft(a.days_left)];
  if (a.projected && a.status !== "overdue") parts.push(t.projected(niceDate(a.projected)));
  else if (a.progress === 0 && a.expected >= 0.1) parts.push(t.noPace);
  return parts.join(" · ");
}

function goalMovement(goal) {
  const r = goal.activity;
  if (!r) return t.noRepo;
  if (!r.commits) return t.noCommits;
  const midnight = new Date().setHours(0, 0, 0, 0);
  return `${t.commitsWeek(r.commits_last_7_days)}, ${t.lastCommit(Math.ceil((midnight - r.last_commit_ms) / DAY))}`;
}

function goalRow(goal) {
  const active = goal.state === "active";
  return `<button class="goal" data-goal="${esc(goal.id)}">
    <span class="goal-top"><span class="goal-name"><b>${esc(goal.title)}</b><em>${esc(goal.client)}</em></span>${pill(goal)}</span>
    ${active ? `${goalBar(goal)}
    <span class="goal-line"><span>${goalNumbers(goal)}</span><span>${esc(goalPace(goal))}</span></span>
    <span class="goal-line muted"><span>${esc(goalMovement(goal))}</span></span>` : ""}
  </button>`;
}

function renderGoals(reply) {
  state.goals = reply;
  const active = reply.goals.filter((g) => g.state === "active");
  const closed = reply.goals.filter((g) => g.state !== "active");
  // What needs attention first, then what is due sooner.
  const order = ["overdue", "at_risk", "behind", "unmeasured", "on_track", "reached"];
  active.sort((a, b) => order.indexOf(a.assessment.status) - order.indexOf(b.assessment.status) || a.due.localeCompare(b.due));
  $("goal-new").hidden = !reply.goals.length;
  const open = $("goals-body").querySelector("details")?.open;
  $("goals-body").innerHTML = reply.goals.length
    ? `<div class="goals">${active.map(goalRow).join("")}</div>
       ${closed.length ? `<details class="manual"${open ? " open" : ""}><summary>${esc(t.closedGoals(closed.length))}</summary><div class="goals">${closed.map(goalRow).join("")}</div></details>` : ""}`
    : `<div class="clients-empty"><p class="hint">${esc(t.goalsEmpty)}</p><button class="primary-btn" data-new-goal>${esc(t.goalNew)}</button></div>`;
  if (goalDialog.open && !goalView.editing) renderGoalDialog();
}

// ---------- Dialog ----------

function renderGoalDialog() {
  const goal = findGoal();
  if (!goal && goalView.id) return goalDialog.close();
  $("goal-heading").textContent = goal && !goalView.editing ? goal.title : goal ? t.goalEdit : t.goalNew;
  $("goal-sub").textContent = goal && !goalView.editing ? goal.client : "";
  $("goal-content").innerHTML = goalView.editing ? goalForm(goal) : goalDetail(goal);
  if (goalView.editing) syncMeasure();
}

function goalDetail(goal) {
  const manual = goal.measure && goal.measure.kind === "manual";
  const client = state.goals.clients.find((c) => c.name === goal.client);
  const active = goal.state === "active";
  const steps = goal.milestones
    .map((m, i) => `<label class="step${m.done_on ? " is-done" : ""}"><input type="checkbox" data-step="${i}" ${m.done_on ? "checked" : ""}><span>${esc(m.title)}</span>${m.done_on ? `<em>${esc(niceDate(m.done_on))}</em>` : ""}</label>`)
    .join("");
  const checkins = [...goal.checkins]
    .reverse()
    .map((c) => `<div class="checkin"><div class="checkin-head"><b>${esc(niceDate(c.date))}</b>${c.value !== null && goal.measure ? `<span>${esc(amount(goal.measure, c.value))}</span>` : ""}${c.by_assistant ? `<em class="tag">${esc(t.byAssistant)}</em>` : ""}</div>
      ${c.note ? `<p>${esc(c.note)}</p>` : ""}${c.next_step ? `<p><b>${esc(t.nextStep)}:</b> ${esc(c.next_step)}</p>` : ""}</div>`)
    .join("");
  const repos = client
    ? client.repos
        .map((r) => `<div class="rule"><b title="${esc(r.path)}">${esc(r.name)}</b><span>${esc(r.error || r.path)}</span><button class="icon-btn" data-unlink="${esc(r.path)}" title="${esc(t.remove)}">${removeIcon}</button></div>`)
        .join("")
    : "";
  const commits = goal.recent_commits
    .map((c) => `<li><em>${esc(new Date(c.at_ms).toLocaleDateString(state.data.lang, { day: "numeric", month: "short" }))}</em>${esc(c.subject)}</li>`)
    .join("");
  return `
    ${goal.outcome ? `<p class="goal-outcome">${esc(goal.outcome)}</p>` : ""}
    <div class="goal-summary">
      <div class="goal-line"><span class="goal-big">${goalNumbers(goal)}</span>${pill(goal)}</div>
      ${goalBar(goal)}
      ${active ? `<p class="hint">${esc([t.timeGone(Math.round(goal.assessment.expected * 100)), goalPace(goal)].join(" · "))}</p>` : ""}
    </div>
    ${steps ? `<section class="conn"><h3>${esc(t.stepsTitle)}</h3><div class="steps-list">${steps}</div></section>` : ""}
    <section class="conn"><h3>${esc(t.checkinsTitle)}</h3>
      ${active ? `<form class="add-row" id="checkin-form">
        ${manual ? `<input name="value" type="number" step="any" class="checkin-value" placeholder="${esc(t.checkinValue)}">` : ""}
        <input name="note" class="grow" placeholder="${esc(t.checkinHint)}"${manual ? "" : " required"}>
        <button class="ghost-btn">${esc(t.checkinSave)}</button></form>` : ""}
      ${checkins}
    </section>
    <section class="conn">
      <div class="conn-head"><h3>${esc(t.reposTitle(goal.client))}</h3>${client ? `<button class="ghost-btn" data-link-repo>${esc(t.repoLink)}</button>` : ""}</div>
      <p>${esc(t.reposNote)}</p>
      <div class="rule-list">${repos}</div>
      ${goal.activity ? `<p class="goal-moves">${esc(goalMovement(goal))}</p>` : ""}
      ${commits ? `<ul class="commits">${commits}</ul>` : ""}
    </section>
    ${active ? `<section class="conn"><h3>${esc(t.askTitle)}</h3>
      <div class="copy-row"><code id="goal-ask">${esc(t.askText(goal.title, goal.client))}</code><button class="ghost-btn" data-copy-ask>${esc(t.copy)}</button></div></section>` : ""}
    <div class="form-actions goal-actions">
      ${active
        ? `<button class="primary-btn" data-edit>${esc(t.goalEdit)}</button><button class="ghost-btn" data-state="done">${esc(t.markDone)}</button><button class="ghost-btn" data-state="dropped">${esc(t.drop)}</button>`
        : `<button class="primary-btn" data-state="active">${esc(t.reopen)}</button>`}
      <button class="ghost-btn goal-delete" data-delete>${esc(t.del)}</button>
    </div>`;
}

function goalForm(goal) {
  const g = goal || { client: "", title: "", outcome: "", start: state.goals.today, due: addDays(state.goals.today, 90), measure: { kind: "paid", unit: "ARS", from: 0, target: "" }, milestones: [] };
  const kind = g.measure ? g.measure.kind : "none";
  // A goal may belong to a client that was deleted since: keep it listed.
  const names = [...new Set([...state.goals.clients.map((c) => c.name), g.client].filter(Boolean))];
  const currencies = [...new Set(["ARS", "USD", "EUR", ...(kind === "paid" || kind === "rate" ? [g.measure.unit] : [])])];
  const field = (label, html) => `<label class="field"><span>${esc(label)}</span>${html}</label>`;
  return `<form id="goal-form" class="client-edit goal-form">
    ${field(t.clientCol, `<select name="client">${names.map((n) => `<option ${n === g.client ? "selected" : ""}>${esc(n)}</option>`).join("")}</select>`)}
    ${field(t.goalField, `<input name="title" class="name" required maxlength="120" value="${esc(g.title)}" placeholder="${esc(t.goalFieldHint)}">`)}
    ${field(t.goalOutcome, `<input name="outcome" value="${esc(g.outcome)}" placeholder="${esc(t.goalOutcomeHint)}">`)}
    <div class="field-pair">
      ${field(t.goalStart, `<input type="date" name="start" required value="${g.start}">`)}
      ${field(t.goalDue, `<input type="date" name="due" required value="${g.due}">`)}
    </div>
    ${field(t.goalMeasure, `<select name="kind">${Object.entries(t.measureKinds).map(([k, label]) => `<option value="${k}" ${k === kind ? "selected" : ""}>${esc(label)}</option>`).join("")}</select>`)}
    <div class="measure-fields">
      <span data-for="paid rate">${field(t.currency, `<select name="currency">${currencies.map((c) => `<option ${g.measure && c === g.measure.unit ? "selected" : ""}>${esc(c)}</option>`).join("")}</select>`)}</span>
      <span data-for="manual">${field(t.unit, `<input name="unit" value="${esc(kind === "manual" ? g.measure.unit : "")}" placeholder="${esc(t.unitHint)}">`)}</span>
      <span data-for="manual">${field(t.from, `<input name="from" type="number" step="any" value="${kind === "manual" ? g.measure.from : 0}">`)}</span>
      <span data-for="paid rate hours manual">${field(t.target, `<input name="target" type="number" step="any" value="${g.measure ? g.measure.target : ""}">`)}</span>
    </div>
    <div class="baseline" id="goal-baseline"></div>
    ${field(t.goalSteps, `<textarea name="steps" rows="4" placeholder="${esc(t.goalStepsHint)}">${esc(g.milestones.map((m) => m.title).join("\n"))}</textarea>`)}
    <div class="form-actions"><button class="primary-btn">${esc(t.goalSave)}</button><button type="button" class="ghost-btn" data-cancel>${esc(t.cancel)}</button></div>
  </form>`;
}

// Two significant digits: a target is a round number.
function round(n) {
  const unit = 10 ** Math.max(0, Math.floor(Math.log10(n)) - 1);
  return Math.ceil(n / unit) * unit;
}

// Shows the fields of the chosen measure, and what the client gave lately
// next to a target well above it.
function syncMeasure() {
  const form = $("goal-form");
  const kind = form.elements.kind.value;
  for (const box of form.querySelectorAll("[data-for]")) box.hidden = !box.dataset.for.split(" ").includes(kind);
  form.elements.target.required = kind !== "none";
  form.elements.due.min = form.elements.start.value ? addDays(form.elements.start.value, 1) : "";

  const box = $("goal-baseline");
  box.innerHTML = "";
  if (kind === "none" || kind === "manual") return;
  const client = state.goals.clients.find((c) => c.name === form.elements.client.value);
  const measure = { kind, unit: form.elements.currency.value };
  const base = client && client.baseline;
  const inCurrency = (list) => (list.find((m) => m.currency === measure.unit) || { amount: 0 }).amount;
  const now = !base ? 0 : kind === "hours" ? base.ms / 3600000 : inCurrency(kind === "paid" ? base.paid : base.per_hour);
  const days = state.goals.baseline_days;
  if (now <= 0) {
    box.innerHTML = `<p class="hint">${esc(t.baselineNone(days))}</p>`;
    return;
  }
  const length = Math.max(1, (new Date(form.elements.due.value) - new Date(form.elements.start.value)) / DAY || days);
  const pace = kind === "rate" ? now : (now / days) * length;
  const high = round(pace * (kind === "rate" ? 1.5 : 2));
  const text = kind === "rate" ? t.baselineRate(amount(measure, now), days) : t.baselineBuild(amount(measure, now), days, amount(measure, Math.round(pace)));
  box.innerHTML = `<p class="hint">${esc(text)}</p><button type="button" class="chip-btn" data-aim="${high}">${esc(t.aimHigh(amount(measure, high)))}</button>`;
}

async function goalCommand(command, args) {
  const error = $("goal-error");
  error.hidden = true;
  try {
    const reply = await invoke(command, args);
    goalsLoadedAt = Date.now();
    if (reply.saved_id) {
      goalView.id = reply.saved_id;
      goalView.editing = false;
    }
    renderGoals(reply);
  } catch (problem) {
    error.textContent = String(problem);
    error.hidden = false;
    error.scrollIntoView({ block: "nearest" });
  }
}

function openGoal(id) {
  if (!id && !state.goals.clients.length) {
    toast(t.goalsNeedClient);
    return openClients(true);
  }
  goalView.id = id;
  goalView.editing = !id;
  $("goal-error").hidden = true;
  renderGoalDialog();
  goalDialog.showModal();
}

// The list of clients may have just changed: ask for it again.
async function newGoal() {
  await loadGoals(true);
  if (state.goals) openGoal(null);
}

$("goal-new").addEventListener("click", newGoal);
$("goals-body").addEventListener("click", (event) => {
  if (event.target.closest("[data-new-goal]")) return newGoal();
  const row = event.target.closest("[data-goal]");
  if (row) openGoal(row.dataset.goal);
});
$("goal-close").addEventListener("click", () => goalDialog.close());
clientsDialog.addEventListener("close", () => loadGoals(true));

goalDialog.addEventListener("click", async (event) => {
  if (event.target === goalDialog) {
    // A click outside does not throw away what is being written.
    if (!goalView.editing) goalDialog.close();
    return;
  }
  const button = event.target.closest("button");
  if (!button) return;
  const goal = findGoal();
  const id = goalView.id;
  if ("aim" in button.dataset) $("goal-form").elements.target.value = button.dataset.aim;
  else if ("cancel" in button.dataset) {
    if (!goal) return goalDialog.close();
    goalView.editing = false;
    renderGoalDialog();
  } else if ("edit" in button.dataset) {
    goalView.editing = true;
    renderGoalDialog();
  } else if ("state" in button.dataset) goalCommand("set_goal_state", { id, value: button.dataset.state });
  else if ("linkRepo" in button.dataset) {
    button.disabled = true;
    await goalCommand("link_repo", { client: goal.client });
    button.disabled = false;
  } else if ("unlink" in button.dataset) goalCommand("unlink_repo", { client: goal.client, path: button.dataset.unlink });
  else if ("copyAsk" in button.dataset) {
    await navigator.clipboard.writeText($("goal-ask").textContent);
    button.textContent = t.copied;
  } else if ("delete" in button.dataset) {
    if (!button.classList.contains("is-sure")) {
      button.classList.add("is-sure");
      button.textContent = t.delSure;
      return;
    }
    goalCommand("delete_goal", { id });
  }
});
goalDialog.addEventListener("change", (event) => {
  if (event.target.dataset.step !== undefined) {
    return goalCommand("set_goal_step", { id: goalView.id, index: Number(event.target.dataset.step), done: event.target.checked });
  }
  // Only for the fields it depends on: redrawing on any other would take the
  // "Aim high" button away from under a click.
  if (goalView.editing && ["client", "start", "due", "kind", "currency"].includes(event.target.name)) syncMeasure();
});
goalDialog.addEventListener("submit", (event) => {
  event.preventDefault();
  const form = event.target.elements;
  if (event.target.id === "checkin-form") {
    const value = form.value && form.value.value !== "" ? Number(form.value.value) : null;
    if (value === null && !form.note.value.trim()) return;
    return goalCommand("check_in_goal", { id: goalView.id, note: form.note.value, value });
  }
  const old = findGoal();
  const kind = form.kind.value;
  const done = new Map(old ? old.milestones.map((m) => [m.title, m.done_on]) : []);
  goalCommand("save_goal", {
    goal: {
      id: goalView.id || "",
      client: form.client.value,
      title: form.title.value,
      outcome: form.outcome.value,
      start: form.start.value,
      due: form.due.value,
      measure: kind === "none" ? null : {
        kind,
        unit: kind === "manual" ? form.unit.value : kind === "hours" ? "" : form.currency.value,
        from: kind === "manual" ? Number(form.from.value) : 0,
        target: Number(form.target.value),
      },
      milestones: form.steps.value.split("\n").map((s) => s.trim()).filter(Boolean).map((title) => ({ title, done_on: done.get(title) || null })),
    },
  });
});
