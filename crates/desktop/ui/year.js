// The plan for the year, in four steps, next to the OKRs it feeds. Loaded
// after goals.js, here and in the web panel; it draws its own dialog.

Object.assign(TEXT.en, {
  yearTitle: (y) => `${y} goals`, yearLead: "Four steps, half an hour. Everything saves on its own.",
  yearInvite: (y) => `Before the numbers, decide what you want ${y} to be like: four short steps, from what made you happy to what you do this week.`,
  yearStart: "Start", yearOpen: "See the plan", yearWeek: "This week", yearWeekNew: "Set your goal for this week",
  yearSteps: ["Review", "Sense", "Visualize", "Plan"], yearNext: "Next", yearBack: "Back", yearDone: "Done",
  yearReview: "Go through your calendar, messages and photos month by month. Write down at least one moment you are grateful for in each.",
  yearKinds: { experience: "Experience", person: "People", thing: "Thing" }, yearKind: "Kind", yearMoment: "What was good?", yearMore: "Another one for this month",
  yearCount: (n) => `${n} of 12 moments`, yearMost: (kind, n) => `what repeats most: ${kind.toLowerCase()} (${n})`,
  yearHurts: "What bothers you today?", yearHurtsNote: "For each thing, ask why until you reach the cause. That is what you change, not the symptom.",
  yearWhat: "What bothers you", yearRoot: "Root cause",
  yearEnvy: "Who do you envy, in a good way?", yearEnvyNote: "It points at what you want and have not said out loud.", yearWho: "Who", yearTheirs: "What of theirs you want",
  yearAdd: "Add another",
  yearVision: (y) => `Imagine an ordinary day at the end of ${y}, as if it were a film. Write it in the present: where you are, who with, what you work on, what no longer bothers you.`,
  yearVisionHint: "I wake up without an alarm. I work four days a week, with three clients I like…",
  yearKeep: "To keep", yearFix: "To solve", yearWant: "To reach",
   yearHalf: (m) => `Halfway, in ${m}: what has already happened?`, yearQuarter: (m) => `In three months, in ${m}: what is the first milestone?`,
  yearHabits: "What habits keep it going?", yearThisWeek: "One concrete thing for this week", yearToOkr: "Turn the three-month milestone into an OKR", yearSaved: "Saved",
  yearAreaNew: "What do you want here?", yearMeasure: "Measure it",
  yearAreas: (y) => `What do you want in each area by the end of ${y}? One line each; leave out the ones that do not matter this year.`, yearAreaOkr: "Turn into an OKR", yearThen: "And now backwards: from that day to this week.",
  yearAsk: "Or do it talking with your assistant: copy this to Claude or ChatGPT, connected to Tu Hora Vale", yearAskText: (y) => `Let's do my ${y} goals in Tu Hora Vale: read what I have, take me through the four steps one question at a time, and save it as I answer.`,
});
Object.assign(TEXT.es, {
  yearTitle: (y) => `Metas ${y}`, yearLead: "Cuatro pasos, media hora. Todo se guarda solo.",
  yearInvite: (y) => `Antes de los números, decidí cómo querés que sea tu ${y}: cuatro pasos cortos, desde lo que te hizo bien hasta lo que hacés esta semana.`,
  yearStart: "Empezar", yearOpen: "Ver el plan", yearWeek: "Esta semana", yearWeekNew: "Poné tu objetivo de esta semana",
  yearSteps: ["Revisar", "Sentir", "Visualizar", "Planificar"], yearNext: "Siguiente", yearBack: "Atrás", yearDone: "Listo",
  yearReview: "Recorré tu calendario, tus mensajes y tus fotos mes a mes. Anotá al menos un momento que agradezcas de cada uno.",
  yearKinds: { experience: "Experiencia", person: "Personas", thing: "Cosa" }, yearKind: "Tipo", yearMoment: "¿Qué estuvo bueno?", yearMore: "Otro de este mes",
  yearCount: (n) => `${n} de 12 momentos`, yearMost: (kind, n) => `lo que más se repite: ${kind.toLowerCase()} (${n})`,
  yearHurts: "¿Qué te molesta hoy?", yearHurtsNote: "Con cada cosa preguntate por qué hasta llegar a la causa. Eso es lo que se cambia, no el síntoma.",
  yearWhat: "Lo que te molesta", yearRoot: "Causa de fondo",
  yearEnvy: "¿A quién le tenés envidia sana?", yearEnvyNote: "Te señala algo que querés y todavía no dijiste en voz alta.", yearWho: "Quién", yearTheirs: "Qué de lo suyo querés",
  yearAdd: "Agregar otra",
  yearVision: (y) => `Imaginá un día común de fines de ${y}, como si fuera una película. Escribilo en presente: dónde estás, con quién, en qué trabajás, qué ya no te molesta.`,
  yearVisionHint: "Me despierto sin despertador. Trabajo cuatro días por semana, con tres clientes que me gustan…",
  yearKeep: "Para conservar", yearFix: "Para resolver", yearWant: "Para alcanzar",
   yearHalf: (m) => `A mitad de camino, en ${m}: ¿qué ya pasó?`, yearQuarter: (m) => `En tres meses, en ${m}: ¿cuál es el primer hito?`,
  yearHabits: "¿Qué hábitos lo sostienen?", yearThisWeek: "Una cosa concreta para esta semana", yearToOkr: "Convertir el hito de tres meses en un OKR", yearSaved: "Guardado",
  yearAreaNew: "¿Qué querés acá?", yearMeasure: "Medirla",
  yearAreas: (y) => `¿Qué querés en cada área para fines de ${y}? Una línea por cada una; dejá vacías las que este año no importan.`, yearAreaOkr: "Convertir en OKR", yearThen: "Y ahora para atrás: desde ese día hasta esta semana.",
  yearAsk: "O hacelo charlando con tu asistente: copiale esto a Claude o ChatGPT, conectado a Tu Hora Vale", yearAskText: (y) => `Hagamos mis Metas ${y} en Tu Hora Vale: leé lo que ya tengo, llevame por los cuatro pasos de a una pregunta por vez y guardalo a medida que te contesto.`,
});

const yearDialog = document.createElement("dialog");
yearDialog.id = "year-dialog";
yearDialog.setAttribute("aria-labelledby", "year-heading");
document.body.append(yearDialog);
const yearCard = document.createElement("div");
$("goals-body").before(yearCard);

const yearView = { step: 0, plan: null };
// From November on, the year to plan is the next one.
const planYear = () => {
  const [year, month] = state.goals.today.split("-").map(Number);
  return String(month >= 11 ? year + 1 : year);
};
const emptyYear = () => ({ thanks: [], frustrations: [], envies: [], vision: "", areas: {}, half: "", quarter: "", habits: "", week: "", week_set: "", week_done: false });
const savedYear = () => state.goals.years?.[planYear()];
const monthName = (month, withYear) => new Date(`${month}-15T12:00:00`).toLocaleDateString(state.data.lang, { month: "long", ...(withYear ? { year: "numeric" } : {}) });
const weekStart = (day) => {
  const date = new Date(`${day}T12:00:00Z`);
  date.setUTCDate(date.getUTCDate() - ((date.getUTCDay() + 6) % 7));
  return date.toISOString().slice(0, 10);
};
const thisWeek = (plan) => Boolean(plan.week && plan.week_set && weekStart(plan.week_set) === weekStart(state.goals.today));

// Which of the four steps already say something.
const yearProgress = (plan) => [plan.thanks.length >= 12, plan.frustrations.length + plan.envies.length > 0, Boolean(plan.vision), Object.keys(plan.areas || {}).length > 0 || Boolean(plan.quarter)];

const areaGoals = (key) => state.goals.goals.filter((g) => g.area === key && g.state === "active");
const areaScore = (goals) => goals.reduce((sum, g) => sum + g.assessment.score, 0) / (goals.length || 1);

// The year as a wheel: a slice per area of life, filled as far as its OKRs
// have got.
function yearWheel(year, plan) {
  const keys = Object.keys(t.areas);
  const turn = (Math.PI * 2) / keys.length;
  const at = (angle, r) => `${(200 + r * Math.sin(angle)).toFixed(1)} ${(200 - r * Math.cos(angle)).toFixed(1)}`;
  const slice = (i, from, to) => {
    // The same gap between slices all along their sides.
    const [a, b] = [i * turn, (i + 1) * turn];
    const [outer, inner] = [3 / to, 3 / from];
    return `M${at(a + inner, from)}L${at(a + outer, to)}A${to} ${to} 0 0 1 ${at(b - outer, to)}L${at(b - inner, from)}A${from} ${from} 0 0 0 ${at(a + inner, from)}Z`;
  };
  const slices = keys.map((key, i) => {
    const goals = areaGoals(key);
    const done = goals.length ? areaScore(goals) : 0;
    const [x, y] = at((i + 0.5) * turn, 177).split(" ");
    return `<g style="--tone: var(${AREA_LOOK[key][0]})" class="${plan.areas?.[key] || goals.length ? "is-set" : ""}"><path class="slice" d="${slice(i, 58, 152)}"/>${done ? `<path class="fill" d="${slice(i, 58, 58 + 94 * Math.min(1, done))}"/>` : ""}
      <g transform="translate(${x - 14} ${y - 14}) scale(1.17)" class="mark">${AREA_LOOK[key][1]}</g></g>`;
  });
  return `<svg class="year-wheel${savedYear() ? "" : " is-new"}" viewBox="0 0 400 400" aria-hidden="true">${slices.join("")}<text x="200" y="211">${year}</text></svg>`;
}

function areaRow(key, plan) {
  const goals = areaGoals(key);
  const text = plan.areas?.[key] || goals[0]?.title;
  return `<button type="button" class="area-row${text ? "" : " is-empty"}" style="--tone: var(${AREA_LOOK[key][0]})" data-year-tile="${key}">${areaIcon(key)}
    <span><em>${esc(t.areas[key])}</em><b>${esc(text || t.yearAreaNew)}</b></span>${goals.some((g) => g.assessment.status !== "not_started") ? `<strong>${score(areaScore(goals))}</strong>` : text && !goals.length ? `<small>${esc(t.yearMeasure)}</small>` : ""}</button>`;
}

function renderYearCard() {
  const saved = savedYear();
  const plan = { ...emptyYear(), ...(saved || {}) };
  const year = planYear();
  const done = yearProgress(plan);
  const vision = plan.vision.split("\n")[0];
  const week = !saved ? ""
    : thisWeek(plan) ? `<label class="year-week${plan.week_done ? " is-done" : ""}"><input type="checkbox" data-year-week ${plan.week_done ? "checked" : ""}><span><em>${esc(t.yearWeek)}</em><b>${esc(plan.week)}</b></span></label>`
    : `<button type="button" class="year-week" data-year-open="3"><span><em>${esc(t.yearWeek)}</em><b>${esc(t.yearWeekNew)}</b></span></button>`;
  // The goals under way are already on the page: here only what has none.
  const under = state.goals.goals.some((g) => g.state === "active");
  const rows = Object.keys(t.areas).filter((key) => !under || !(areaGoals(key).length || plan.areas?.[key]));
  yearCard.className = `year-card${under ? " is-brief" : ""}`;
  yearCard.innerHTML = `${yearWheel(year, plan)}
    <div class="year-side"><h3>${esc(t.yearTitle(year))}</h3>
      <p class="${vision ? "year-quote" : ""}">${esc(vision || t.yearInvite(year))}</p>
      ${week}
      ${saved && done.includes(false) ? `<div class="year-progress">${t.yearSteps.map((name, i) => `<button type="button" data-year-open="${i}" ${done[i] ? 'class="is-done"' : ""}>${esc(name)}</button>`).join("")}</div>` : ""}
      <button type="button" class="year-go" data-year-open>${esc(saved ? t.yearOpen : t.yearStart)}</button></div>
    ${rows.length ? `<div class="area-rows">${rows.map((key) => areaRow(key, plan)).join("")}</div>` : ""}`;
}

function openYear(step) {
  yearView.plan = { ...emptyYear(), ...structuredClone(savedYear() || {}) };
  yearView.step = step;
  renderYear();
  yearDialog.showModal();
}

const pairRows = (name, list, what, why) => {
  const rows = [...list, ...Array(Math.max(0, 2 - list.length)).fill({ what: "", why: "" })];
  return `<div data-list="${name}">${rows.map((p) => pairRow(p, what, why)).join("")}</div>
    <button type="button" class="chip-btn" data-year-add="${name}">${esc(t.yearAdd)}</button>`;
};
const pairRow = (p, what, why) => `<div class="year-pair"><input name="what" value="${esc(p.what)}" placeholder="${esc(what)}" aria-label="${esc(what)}"><input name="why" value="${esc(p.why)}" placeholder="${esc(why)}" aria-label="${esc(why)}"></div>`;
const thanksRow = (m, first) => `<div class="year-thanks" data-month="${m.month}"><span>${first ? esc(monthName(m.month)) : ""}</span>
  <input name="text" value="${esc(m.text)}" placeholder="${esc(t.yearMoment)}" aria-label="${esc(`${t.yearMoment} ${monthName(m.month, true)}`)}">
  <select name="kind" aria-label="${esc(t.yearKind)}">${options([["", t.yearKind], ...Object.entries(t.yearKinds)], m.kind)}</select>
  <button type="button" class="icon-btn" data-year-more title="${esc(t.yearMore)}" aria-label="${esc(t.yearMore)}">+</button></div>`;
const area = (name, label, rows, hint = "") => field(label, `<textarea name="${name}" rows="${rows}" placeholder="${esc(hint)}">${esc(yearView.plan[name])}</textarea>`);

const yearSteps = [
  (plan, year) => {
    const months = Array.from({ length: 12 }, (_, i) => `${year - 1}-${String(i + 1).padStart(2, "0")}`);
    const rows = months.flatMap((month) => {
      const own = plan.thanks.filter((m) => m.month === month);
      return (own.length ? own : [{ month, text: "", kind: "" }]).map((m, i) => thanksRow(m, i === 0));
    });
    return `<p>${esc(t.yearReview)}</p><div class="goal-bar year-moments"><span id="year-bar"></span></div><p class="hint" id="year-count"></p><div data-list="thanks">${rows.join("")}</div>`;
  },
  (plan) => `<h3>${esc(t.yearHurts)}</h3><p class="hint">${esc(t.yearHurtsNote)}</p>${pairRows("frustrations", plan.frustrations, t.yearWhat, t.yearRoot)}
    <h3>${esc(t.yearEnvy)}</h3><p class="hint">${esc(t.yearEnvyNote)}</p>${pairRows("envies", plan.envies, t.yearWho, t.yearTheirs)}`,
  (plan, year) => {
    const recall = [[t.yearKeep, plan.thanks.map((m) => m.text)], [t.yearFix, plan.frustrations.map((p) => p.why || p.what)], [t.yearWant, plan.envies.map((p) => p.why || p.what)]]
      .filter(([, list]) => list.length)
      .map(([title, list]) => `<p><b>${esc(title)}:</b> ${esc(list.join(" · "))}</p>`)
      .join("");
    return `<div class="year-recall">${recall}</div>${area("vision", t.yearVision(year), 9, t.yearVisionHint)}`;
  },
  (plan, year) => `<p>${esc(t.yearAreas(year))}</p>
    ${Object.entries(t.areas).map(([key, name]) => `<div class="year-area"><label for="area-${key}">${areaIcon(key)}${esc(name)}</label><input id="area-${key}" data-area="${key}" maxlength="120" value="${esc(plan.areas[key] || "")}" placeholder="${esc(t.areaHints[key][0])}"><button type="button" class="ghost-btn" data-year-area="${key}" title="${esc(t.yearAreaOkr)}" aria-label="${esc(`${t.yearAreaOkr}: ${name}`)}">OKR</button></div>`).join("")}
    <p class="year-then">${esc(t.yearThen)}</p>
    ${area("half", t.yearHalf(monthName(`${year}-06`, true)), 3)}${area("quarter", t.yearQuarter(monthName(`${year}-03`, true)), 2)}
    <button type="button" class="chip-btn" data-year-okr>${esc(t.yearToOkr)}</button>
    ${area("habits", t.yearHabits, 2)}${field(t.yearThisWeek, `<input name="week" maxlength="200" value="${esc(thisWeek(plan) ? plan.week : "")}">`)}`,
];

function renderYear() {
  const { step, plan } = yearView;
  const year = Number(planYear());
  yearDialog.innerHTML = `<div class="dialog-head"><div><h2 id="year-heading">${esc(t.yearTitle(year))}</h2><p>${esc(t.yearLead)}</p></div>
      <button class="icon-btn" data-year-close title="${esc(t.close)}" aria-label="${esc(t.close)}">${removeIcon}</button></div>
    <div class="year-steps">${t.yearSteps.map((name, i) => `<button type="button" data-year-step="${i}" class="${yearProgress(plan)[i] ? "is-done" : ""}" ${i === step ? 'aria-current="step"' : ""}><i>${i + 1}</i>${esc(name)}</button>`).join("")}</div>
    <form class="client-edit goal-form year-form">${yearSteps[step](plan, year)}
    <p class="conn-error" id="year-error" hidden></p>
    <div class="form-actions">${step < 3 ? `<button class="primary-btn">${esc(t.yearNext)}</button>` : `<button class="primary-btn">${esc(t.yearDone)}</button>`}
      ${step ? `<button type="button" class="ghost-btn" data-year-step="${step - 1}">${esc(t.yearBack)}</button>` : ""}<span class="hint" id="year-saved" role="status"></span></div></form>
    <section class="conn"><p>${esc(t.yearAsk)}</p><div class="copy-row"><code id="year-ask">${esc(t.yearAskText(year))}</code><button type="button" class="ghost-btn" data-year-copy>${esc(t.copy)}</button></div></section>`;
  countThanks();
}

function countThanks() {
  if (yearView.step !== 0) return;
  const { thanks } = yearView.plan;
  const times = Object.keys(t.yearKinds).map((kind) => [kind, thanks.filter((m) => m.kind === kind).length]).sort((a, b) => b[1] - a[1]);
  const [kind, n] = times[0];
  $("year-bar").style.width = `${Math.min(100, (thanks.length / 12) * 100)}%`;
  $("year-count").textContent = [t.yearCount(thanks.length), n > 1 ? t.yearMost(t.yearKinds[kind], n) : ""].filter(Boolean).join(" · ");
}

// Takes into the plan what the step on screen says.
function readYear() {
  const { plan } = yearView;
  const value = (row, name) => row.querySelector(`[name="${name}"]`).value.trim();
  for (const list of yearDialog.querySelectorAll("[data-list]")) {
    const rows = [...list.children];
    plan[list.dataset.list] = list.dataset.list === "thanks"
      ? rows.map((r) => ({ month: r.dataset.month, text: value(r, "text"), kind: value(r, "kind") })).filter((m) => m.text)
      : rows.map((r) => ({ what: value(r, "what"), why: value(r, "why") })).filter((p) => p.what || p.why);
  }
  for (const box of yearDialog.querySelectorAll("textarea")) plan[box.name] = box.value.trim();
  const areas = [...yearDialog.querySelectorAll("[data-area]")];
  if (areas.length) plan.areas = Object.fromEntries(areas.map((box) => [box.dataset.area, box.value.trim()]).filter(([, text]) => text));
  const week = yearDialog.querySelector('[name="week"]');
  if (week && week.value.trim() && (week.value.trim() !== plan.week || !thisWeek(plan))) {
    Object.assign(plan, { week: week.value.trim(), week_set: state.goals.today, week_done: false });
  } else if (week && !week.value.trim() && thisWeek(plan)) Object.assign(plan, { week: "", week_set: "", week_done: false });
}

async function saveYear(plan) {
  const text = JSON.stringify(plan);
  if (text === JSON.stringify(savedYear() || emptyYear())) return true;
  try {
    const reply = await invoke("save_year", { year: planYear(), plan });
    goalsLoadedAt = Date.now();
    renderGoals(reply);
    // What was typed while it was being saved stays in the plan on screen.
    if (yearView.plan) yearView.plan.updated_ms = savedYear().updated_ms;
    if ($("year-saved")) $("year-saved").textContent = t.yearSaved;
    return true;
  } catch (problem) {
    if (!yearDialog.open) toast(String(problem));
    else {
      $("year-error").textContent = String(problem);
      $("year-error").hidden = false;
    }
    return false;
  }
}

async function leaveStep(next) {
  readYear();
  if (!(await saveYear(yearView.plan))) return;
  if (next === null) return yearDialog.close();
  yearView.step = next;
  renderYear();
  yearDialog.scrollTop = 0;
}

yearCard.addEventListener("click", (event) => {
  const tile = event.target.closest("[data-year-tile]")?.dataset.yearTile;
  if (tile) {
    const goals = areaGoals(tile);
    if (goals.length) return openGoal(goals[0].id);
    const title = savedYear()?.areas?.[tile];
    if (title) return newGoal({ area: tile, title });
    openYear(3);
    return $(`area-${tile}`).focus();
  }
  const open = event.target.closest("[data-year-open]");
  // A plan already written opens where the week is.
  if (open) openYear(open.dataset.yearOpen ? Number(open.dataset.yearOpen) : savedYear()?.vision ? 3 : 0);
});
yearCard.addEventListener("change", (event) => {
  if ("yearWeek" in event.target.dataset) saveYear({ ...savedYear(), week_done: event.target.checked });
});
yearDialog.addEventListener("click", async (event) => {
  const button = event.target.closest("button[type=button], [data-year-close]");
  if (!button) return;
  const data = button.dataset;
  if ("yearClose" in data) leaveStep(null);
  else if ("yearStep" in data) leaveStep(Number(data.yearStep));
  else if ("yearCopy" in data) {
    await navigator.clipboard.writeText($("year-ask").textContent);
    button.textContent = t.copied;
  } else if ("yearMore" in data) {
    const row = button.closest("[data-month]");
    row.insertAdjacentHTML("afterend", thanksRow({ month: row.dataset.month, text: "", kind: "" }, false));
    row.nextElementSibling.querySelector("input").focus();
  } else if ("yearAdd" in data) {
    const hurts = data.yearAdd === "frustrations";
    const list = yearDialog.querySelector(`[data-list="${data.yearAdd}"]`);
    list.insertAdjacentHTML("beforeend", hurts ? pairRow({ what: "", why: "" }, t.yearWhat, t.yearRoot) : pairRow({ what: "", why: "" }, t.yearWho, t.yearTheirs));
    list.lastElementChild.querySelector("input").focus();
  } else if ("yearOkr" in data) {
    await leaveStep(null);
    if (!yearDialog.open) newGoal({ title: yearView.plan.quarter.split("\n")[0].slice(0, 120) });
  } else if ("yearArea" in data) {
    await leaveStep(null);
    if (!yearDialog.open) newGoal({ area: data.yearArea, title: yearView.plan.areas[data.yearArea] || "" });
  }
});
yearDialog.addEventListener("change", () => {
  readYear();
  countThanks();
  saveYear(yearView.plan);
});
// Escape closes it too: keep what was being written.
yearDialog.addEventListener("cancel", (event) => {
  event.preventDefault();
  leaveStep(null);
});
yearDialog.addEventListener("submit", (event) => {
  event.preventDefault();
  leaveStep(yearView.step < 3 ? yearView.step + 1 : null);
});
