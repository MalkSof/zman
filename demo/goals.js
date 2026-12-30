// OKRs per client: the card of the dashboard and its dialog. Loaded after
// app.js, whose helpers it uses ($, esc, t, TEXT, state, invoke...). The web
// panel loads this same file with its own helpers and `state.web` set.

Object.assign(TEXT.en, {
  goalsTitle: "My goals", goalNew: "New goal",
  // The screen in three parts, in this order.
  goalParts: { money: "Money goals", work: "Work goals", personal: "Personal goals" },
  krNow: "Today", krGoal: "Goal", krGoalBy: (month) => `Goal for ${month}`,
  nextMilestone: (when) => `Next milestone, ${when}`, milestonesTitle: "Milestones of the year", otherNumbers: "The other numbers", whyTitle: "Why it matters",
  todayTitle: "To do today", todayNote: "The next step of your goals. A few are enough: tick one and you are closer.",
  todayDone: "Done for today. If you feel like more, each goal shows its next step.", todayNone: "No goal has a task yet. Open one, choose Edit and write its first step.", nextTask: "Next step",
  doNow: "What to do now", noTask: "Nothing written down yet. Edit the goal and add the next task.", updateGoal: "Write down how it is going", historyTitle: "How it has been going", moreTitle: "More options",
  goalsEmpty: "Choose one ambitious objective, for an area of your life or for a client, and the two or three numbers that would prove you got there. Every week you check in; Tu Hora Vale tells you whether you are on pace, and for a client it shows the commits of the project next to the results.",
  areas: { spiritual: "Spiritual", money: "Money", projects: "Projects", health: "Health", family: "Family and friends", learning: "Learning", rest: "Rest and fun" },
  aboutField: "What is it about?", areasGroup: "Areas of my life", clientsGroup: "Clients",
  // Per area: an objective, a key result and its unit.
  areaHints: {
    spiritual: ["Live with more presence and gratitude", "Study time per week", "minutes"], money: ["Earn with ease", "Savings", "USD"],
    projects: ["My own product stands on its own", "Active users", "users"], health: ["Wake up with energy", "Workouts per week", "workouts"],
    family: ["Be there for the people I love", "Dinners together per week", "dinners"], learning: ["Speak English without thinking", "Hours of practice per week", "hours"],
    rest: ["Really switch off", "Days off per month", "days"],
  },
  krKindsAll: { paid: "Everything my clients pay me", rate: "What I earn per hour, all clients together" },
  goalsTooMany: (n) => `${n} open objectives. The method works with few: three to five at most, or none gets your focus.`,
  // The traffic light: green, yellow and red, always with its words.
  goalStatus: { not_started: "Not started", reached: "Achieved", on_track: "Going well", behind: "Push harder", at_risk: "Change the goal", missed: "Not achieved" },
  lightNote: { behind: "It is below the pace it needs. Do the next step this week and it can still get there.", at_risk: "At this pace it will not get there. Change the plan, or set a goal you can reach." },
  lightChange: "Change the goal", lightsStart: (date) => `The traffic light turns on when they start, on ${date}`,
  goalState: { done: "Graded", dropped: "Dropped" },
  ambitions: { aspirational: "Aspirational", committed: "Committed" },
  ambitionNotes: { aspirational: "A stretch: you do not know yet how to get there. 70% is already a success; if 100% is certain, aim higher.", committed: "A promise: it has to reach 100%." },
  quarter: (q, year) => `Q${q} ${year}`,
  startsOn: (date) => `starts on ${date}`,
  daysLeft: (n) => (n > 1 ? `${n} days left` : n === 1 ? "1 day left" : n === 0 ? "ends today" : "the cycle ended"),
  projected: (score) => `at this pace it ends at ${score}`,
  shouldBe: (score) => `today it should be at ${score}`,
  successFrom: (score) => `counts as achieved from ${score}`,
  timeGone: (p) => `${p}% of the cycle gone`,
  checkInDue: "Check-in due", gradeDue: "Time to grade it",
  commitsWeek: (n) => (n === 1 ? "1 commit this week" : `${n} commits this week`),
  lastCommit: (days) => (days <= 0 ? "last one today" : days === 1 ? "last one yesterday" : `last one ${days} days ago`),
  commitsCycle: (n) => (n === 1 ? "1 commit in the cycle" : `${n} commits in the cycle`),
  noCommits: "no commits in this cycle", noRepo: "no repository linked",
  closedGoals: (n) => `Closed (${n})`,
  goalField: "Objective: where do you want to go?", goalFieldHint: "The store sells on its own",
  goalFieldNote: "In words, inspiring and without numbers. The numbers go below.",
  goalWhy: "Why does it matter now?", goalWhyHint: "If the store grows, the client renews for a year",
  goalCycle: "Cycle", customCycle: "Other dates", goalStart: "From", goalDue: "To", ambition: "Kind of objective",
  krTitle: "Key results", krNote: "Two to five numbers that prove you got there. Results, not tasks: if you can do it and nothing changes, it is an initiative.",
  krAdd: "Add a key result", krName: "What is achieved?", krNameHint: "Orders per month", krKind: "How is it measured?",
  krKinds: { manual: "A number I report (sales, users…)", paid: "Money this client pays me", rate: "What I earn per hour with this client" },
  krAuto: { paid: "Money received", rate: "Earned per hour" },
  currency: "Currency", unit: "Unit", unitHint: "orders", from: "Today", target: "Target",
  targetLow: "The target must be more than where it is today",
  baselineBuild: (now, days, pace) => `Last ${days} days: ${now}. At that pace the cycle ends at ${pace}.`,
  baselineRate: (now, days) => `Last ${days} days: ${now} per hour.`,
  baselineNone: (days) => `No payments recorded in the last ${days} days.`,
  aimHigh: (value) => `Aim high: ${value}`,
  goalSteps: "Initiatives, one per line", goalStepsNote: "The work you bet on to move those numbers. It does not add to the score. Start one with “Milestone March:” and it shows as the next milestone.", goalStepsHint: "New checkout\nWin back abandoned carts\nFirst campaign",
  goalSave: "Save goal", goalEdit: "Edit", cancel: "Cancel",
  stepsTitle: "All the tasks", checkinsTitle: "Weekly check-in",
  confidence: "Confidence", confidenceHint: "How sure are you of reaching it, from 1 to 10?",
  checkinHint: "What moved the numbers and what did not?", nextHint: "Priority for the next week", checkinValue: "Today", checkinSave: "Save check-in",
  byAssistant: "assistant", nextStep: "Priority",
  advice: {
    number_in_objective: "The objective has a number in it. Move it to a key result and leave the objective in words.",
    few_key_results: "It has a single key result. Add another that keeps the first one honest, for example quality next to quantity.",
    too_easy: "You got to 1 well before the end: the target was low. Raise it.",
    low_confidence: "There is a key result with little confidence. Change the plan now, not at the end of the cycle.",
    grade_it: "The cycle ended. Grade it and write down what you learned before setting the next one.",
  },
  weeksTitle: "Week by week", weeksNote: "Recorded on its own, without you doing anything.", weekScore: (date, score) => `Week of ${date}: ${score}`,
  webReposNote: "Your computer counts the commits of the linked repository and sends only how many there were. Link the folder in the desktop app.",
  reposTitle: (client) => `Repositories of ${client}`,
  reposNote: "The dates and titles of commits are read on this computer; the web panel only gets how many there were. They are evidence of work and never add to the score. If you connect an AI assistant, it can read them too, to tell you whether the work moves the key results.",
  repoLink: "Link a folder…", askTitle: "Ask your assistant",
  askText: (title, client) => `Let's do the check-in of my OKR "${title}" (${client}) in Tu Hora Vale: read the evidence and the commits, ask me for the numbers and the confidence you are missing, tell me honestly whether the work is moving the key results and what the priority is for next week, and save it.`,
  gradeOpen: "Grade and close", gradeTitle: "Grade the cycle", gradeScore: (score, success) => `It ends at ${score}; success was from ${success}. The score is frozen.`,
  learned: "What did you learn? What will you do differently in the next cycle?", learnedTitle: "What you learned",
  gradeSave: (score) => `Close with ${score}`, drop: "Drop it", reopen: "Open again", del: "Delete", delSure: "Delete for good?",
});
Object.assign(TEXT.es, {
  goalsTitle: "Mis metas", goalNew: "Nueva meta",
  // La pantalla en tres partes, en este orden.
  goalParts: { money: "Metas económicas", work: "Metas de trabajo", personal: "Metas personales" },
  krNow: "Hoy", krGoal: "Meta", krGoalBy: (month) => `Meta para ${month}`,
  nextMilestone: (when) => `Próximo hito, ${when}`, milestonesTitle: "Los hitos del año", otherNumbers: "Los otros números", whyTitle: "Por qué importa",
  todayTitle: "Para hacer hoy", todayNote: "El próximo paso de tus metas. Con pocos alcanza: marcá uno y ya estás más cerca.",
  todayDone: "Listo por hoy. Si querés seguir, cada meta muestra su próximo paso.", todayNone: "Ninguna meta tiene tareas todavía. Abrí una, tocá Editar y anotale el primer paso.", nextTask: "Próximo paso",
  doNow: "Qué hacer ahora", noTask: "Todavía no hay nada anotado. Editá la meta y agregá la próxima tarea.", updateGoal: "Anotar cómo voy", historyTitle: "Cómo vengo", moreTitle: "Más opciones",
  goalsEmpty: "Elegí un objetivo ambicioso, de un área de tu vida o de un cliente, y los dos o tres números que probarían que llegaste. Todas las semanas hacés un check-in; Tu Hora Vale te dice si venís en ritmo y, si es de un cliente, te muestra los commits del proyecto al lado de los resultados.",
  areas: { spiritual: "Espiritual", money: "Económica", projects: "Proyectos", health: "Salud", family: "Familia y amigos", learning: "Aprender", rest: "Descanso y disfrute" },
  aboutField: "¿De qué es?", areasGroup: "Áreas de mi vida", clientsGroup: "Clientes",
  // Por área: un objetivo, un resultado clave y su unidad.
  areaHints: {
    spiritual: ["Vivir con más presencia y gratitud", "Tiempo de estudio por semana", "minutos"], money: ["Que la plata deje de preocuparme", "Ahorro", "USD"],
    projects: ["Mi producto propio se sostiene solo", "Usuarios activos", "usuarios"], health: ["Levantarme con energía", "Entrenamientos por semana", "entrenamientos"],
    family: ["Estar presente con los que quiero", "Cenas juntos por semana", "cenas"], learning: ["Hablar inglés sin pensarlo", "Horas de práctica por semana", "horas"],
    rest: ["Desconectar de verdad", "Días libres por mes", "días"],
  },
  krKindsAll: { paid: "Todo lo que me pagan mis clientes", rate: "Lo que gano por hora, con todos mis clientes" },
  goalsTooMany: (n) => `Tenés ${n} objetivos abiertos. El método funciona con pocos: de tres a cinco como mucho, o ninguno tiene tu foco.`,
  // El semáforo: verde, amarillo y rojo, siempre con sus palabras.
  goalStatus: { not_started: "Sin empezar", reached: "Lograda", on_track: "Voy bien", behind: "Poner más fuerza", at_risk: "Cambiar la meta", missed: "No lograda" },
  lightNote: { behind: "Viene por debajo del ritmo que necesita. Hacé el próximo paso esta semana y todavía llega.", at_risk: "A este ritmo no llega. Cambiá el plan o poné una meta que puedas alcanzar." },
  lightChange: "Cambiar la meta", lightsStart: (date) => `El semáforo se prende cuando empiezan, el ${date}`,
  goalState: { done: "Evaluado", dropped: "Abandonado" },
  ambitions: { aspirational: "Aspiracional", committed: "Comprometido" },
  ambitionNotes: { aspirational: "Un salto: todavía no sabés cómo llegar. Con el 70% ya es un éxito; si el 100% es seguro, apuntá más alto.", committed: "Una promesa: tiene que llegar al 100%." },
  quarter: (q, year) => `T${q} ${year}`,
  startsOn: (date) => `empieza el ${date}`,
  daysLeft: (n) => (n > 1 ? `faltan ${n} días` : n === 1 ? "falta 1 día" : n === 0 ? "termina hoy" : "terminó el ciclo"),
  projected: (score) => `a este ritmo termina en ${score}`,
  shouldBe: (score) => `hoy debería estar en ${score}`,
  successFrom: (score) => `cuenta como lograda desde el ${score}`,
  timeGone: (p) => `pasó el ${p}% del ciclo`,
  checkInDue: "Toca actualizarla", gradeDue: "Toca evaluarla",
  commitsWeek: (n) => (n === 1 ? "1 commit esta semana" : `${n} commits esta semana`),
  lastCommit: (days) => (days <= 0 ? "el último hoy" : days === 1 ? "el último ayer" : `el último hace ${days} días`),
  commitsCycle: (n) => (n === 1 ? "1 commit en el ciclo" : `${n} commits en el ciclo`),
  noCommits: "sin commits en este ciclo", noRepo: "sin repositorio conectado",
  closedGoals: (n) => `Cerrados (${n})`,
  goalField: "Objetivo: ¿a dónde querés llegar?", goalFieldHint: "La tienda vende sola",
  goalFieldNote: "En palabras, que entusiasme y sin números. Los números van abajo.",
  goalWhy: "¿Por qué importa ahora?", goalWhyHint: "Si la tienda crece, el cliente renueva por un año",
  goalCycle: "Ciclo", customCycle: "Otras fechas", goalStart: "Desde", goalDue: "Hasta", ambition: "Tipo de objetivo",
  krTitle: "Resultados clave", krNote: "De dos a cinco números que prueban que llegaste. Resultados, no tareas: si lo podés hacer y no cambia nada, es una iniciativa.",
  krAdd: "Agregar un resultado clave", krName: "¿Qué se logra?", krNameHint: "Pedidos por mes", krKind: "¿Cómo se mide?",
  krKinds: { manual: "Un número que anoto yo (ventas, usuarios…)", paid: "Lo que me paga este cliente", rate: "Lo que gano por hora con este cliente" },
  krAuto: { paid: "Cobrado", rate: "Ganado por hora" },
  currency: "Moneda", unit: "Unidad", unitHint: "pedidos", from: "Hoy", target: "Meta",
  targetLow: "La meta tiene que ser mayor que lo de hoy",
  baselineBuild: (now, days, pace) => `Últimos ${days} días: ${now}. A ese ritmo el ciclo termina en ${pace}.`,
  baselineRate: (now, days) => `Últimos ${days} días: ${now} por hora.`,
  baselineNone: (days) => `No hay cobros registrados en los últimos ${days} días.`,
  aimHigh: (value) => `Apuntar alto: ${value}`,
  goalSteps: "Iniciativas, una por línea", goalStepsNote: "El trabajo que apostás a que mueva esos números. No suma puntaje. Si una empieza con «Hito marzo:», se muestra como próximo hito.", goalStepsHint: "Checkout nuevo\nRecuperar carritos abandonados\nPrimera campaña",
  goalSave: "Guardar meta", goalEdit: "Editar", cancel: "Cancelar",
  stepsTitle: "Todas las tareas", checkinsTitle: "Cómo voy esta semana",
  confidence: "Confianza", confidenceHint: "¿Qué tan seguro es que se logre, del 1 al 10?",
  checkinHint: "¿Qué movió los números y qué no?", nextHint: "Prioridad para la semana que viene", checkinValue: "Hoy", checkinSave: "Guardar",
  byAssistant: "asistente", nextStep: "Prioridad",
  advice: {
    number_in_objective: "El objetivo tiene un número adentro. Pasalo a un resultado clave y dejá el objetivo en palabras.",
    few_key_results: "Tiene un solo resultado clave. Sumá otro que lo equilibre, por ejemplo calidad al lado de cantidad.",
    too_easy: "Llegaste a 1 mucho antes del final: la meta era baja. Subila.",
    low_confidence: "Hay un resultado clave con poca confianza. Cambiá el plan ahora, no al final del ciclo.",
    grade_it: "Terminó el ciclo. Evaluálo y anotá qué aprendiste antes de armar el próximo.",
  },
  weeksTitle: "Semana a semana", weeksNote: "Se registra solo, sin que hagas nada.", weekScore: (date, score) => `Semana del ${date}: ${score}`,
  webReposNote: "Tu computadora cuenta los commits del repositorio conectado y manda solo cuántos hubo. La carpeta se conecta en la app de escritorio.",
  reposTitle: (client) => `Repositorios de ${client}`,
  reposNote: "Las fechas y los títulos de los commits se leen en esta computadora; al panel web solo va cuántos hubo. Son evidencia de trabajo y nunca suman puntaje. Si conectás un asistente de IA, también los puede leer, para decirte si el trabajo mueve los resultados clave.",
  repoLink: "Conectar una carpeta…", askTitle: "Preguntale a tu asistente",
  askText: (title, client) => `Hagamos el check-in de mi OKR "${title}" (${client}) en Tu Hora Vale: leé la evidencia y los commits, pedime los números y la confianza que te falten, decime con honestidad si el trabajo está moviendo los resultados clave y cuál es la prioridad de la semana que viene, y guardalo.`,
  gradeOpen: "Evaluar y cerrar", gradeTitle: "Evaluar el ciclo", gradeScore: (score, success) => `Termina en ${score}; el éxito era desde ${success}. El puntaje queda fijo.`,
  learned: "¿Qué aprendiste? ¿Qué vas a hacer distinto en el próximo ciclo?", learnedTitle: "Lo que aprendiste",
  gradeSave: (score) => `Cerrar con ${score}`, drop: "Abandonar", reopen: "Reabrir", del: "Borrar", delSure: "¿Borrar para siempre?",
});

const goalDialog = $("goal-dialog");
// What the dialog shows: `id` of an OKR (null for a new one), the `draft`
// its form is editing, if open, whether it is being graded, and which of its
// folded parts are open.
const goalView = { id: null, draft: null, grading: false, open: new Set() };
const MAX_KEY_RESULTS = 5;
const DAY = 86400000;
const GOALS_EVERY = 5 * 60000; // reading repositories is not for every refresh
let goalsLoadedAt = 0;
let goalsLang = "";

const number = (n) => new Intl.NumberFormat(state.data.lang, { maximumFractionDigits: 1, useGrouping: "always" }).format(n);
// Down, never up: 69.9% is not the 70% of a success.
const percent = (n) => Math.floor(n * 100 + 1e-6);
const score = (n) => `${percent(n)}%`;
const niceDate = (day) => new Date(`${day}T12:00:00`).toLocaleDateString(state.data.lang, { day: "numeric", month: "short", year: "numeric" });
const daysBetween = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / DAY);
const findGoal = () => state.goals && state.goals.goals.find((g) => g.id === goalView.id);
// A drawing and a colour for each area of life.
const AREA_LOOK = {
  spiritual: ["--s7", '<path d="M12 3c.5 3.5 5 5.500 5 10.500a5 5 0 0 1-10 0c0-2 1-3.500 2.200-4.500.3 1.400 1 2 1.800 2C12 8.500 11 6 12 3z"/>'],
  money: ["--s3", '<circle cx="12" cy="12" r="8.500"/><path d="M14.600 9.300c-.5-.7-1.400-1.100-2.600-1.100-1.400 0-2.500.7-2.500 1.800 0 2.600 5.200 1.300 5.200 3.900 0 1.200-1.200 1.900-2.700 1.900-1.300 0-2.200-.5-2.800-1.200M12 6.500v11"/>'],
  projects: ["--s1", '<path d="m12 4-8 4 8 4 8-4-8-4zM4 12l8 4 8-4M4 16l8 4 8-4"/>'],
  health: ["--s8", '<path d="M12 20s-7.500-4.500-7.500-10A4.200 4.200 0 0 1 12 7.400 4.200 4.200 0 0 1 19.500 10c0 5.500-7.500 10-7.500 10z"/>'],
  family: ["--s5", '<circle cx="9" cy="8" r="3"/><path d="M3.500 19c0-3.300 2.400-5.500 5.500-5.500s5.500 2.200 5.500 5.500M15.500 5.300a3 3 0 0 1 0 5.400M17 13.800c2.100.6 3.500 2.600 3.500 5.200"/>'],
  learning: ["--s4", '<path d="M12 6.500C10 5 7.500 4.500 4 4.500v13c3.500 0 6 .5 8 2 2-1.500 4.500-2 8-2v-13c-3.500 0-6 .5-8 2zM12 6.500v13"/>'],
  rest: ["--s2", '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.600 5.600 7 7M17 17l1.400 1.400M18.400 5.600 17 7M7 17l-1.400 1.400"/>'],
};
const areaIcon = (key) => `<i class="area-icon" style="--tone: var(${AREA_LOOK[key][0]})" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${AREA_LOOK[key][1]}</svg></i>`;
const about = (goal) => (goal.area ? t.areas[goal.area] : goal.client);
const krName = (kr) => kr.title || t.krAuto[kr.kind] || "";

// The currency of a key result, also of one reported by hand whose unit
// starts with it ("USD por mes"), and what is left of the unit.
function currencyOf(kr) {
  if (kr.kind !== "manual") return [kr.unit, ""];
  const [, code, rest] = kr.unit.match(/^(ARS|USD|EUR|BRL|UYU|CLP|MXN|GBP)\b\s*(.*)$/) || [];
  return code ? [code, rest] : null;
}
const CURRENCY_SIGN = { ARS: "$", USD: "US$", EUR: "€" };

function amount(kr, value) {
  const [code, rest] = currencyOf(kr) || [];
  if (code) return `${CURRENCY_SIGN[code] || code} ${number(value)}${rest ? ` ${rest}` : ""}`;
  return `${number(value)}${kr.unit ? ` ${kr.unit}` : ""}`;
}

// "Q1 2027" for a whole quarter, its dates for anything else.
function cycleName({ start, due }) {
  const [year, month, day] = start.split("-").map(Number);
  const end = new Date(Date.UTC(year, month + 2, 0)).toISOString().slice(0, 10);
  if (day === 1 && month % 3 === 1 && due === end) return t.quarter((month + 2) / 3, year);
  return `${niceDate(start)} – ${niceDate(due)}`;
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
  const dropped = goal.state === "dropped";
  // Past a success but short of the target is still going well, not done.
  const short = goal.state === "active" && goal.assessment.status === "reached" && goal.assessment.score < 1;
  const status = dropped ? "dropped" : short ? "on_track" : goal.assessment.status;
  return `<span class="goal-pill" data-status="${status}">${esc(dropped ? t.goalState.dropped : t.goalStatus[status])}</span>`;
}

// A bar from 0 to 1, with a mark where it should be by today.
function scoreBar(value, status, mark) {
  const line = mark > 0 && mark < 1 ? `<i style="left:${(mark * 100).toFixed(1)}%" title="${esc(t.shouldBe(score(mark)))}"></i>` : "";
  return `<span class="goal-bar" data-status="${status}"><span style="width:${(value * 100).toFixed(1)}%"></span>${line}</span>`;
}

function goalPace(goal) {
  const a = goal.assessment;
  if (a.status === "not_started") return t.startsOn(niceDate(goal.start));
  const parts = [t.daysLeft(a.days_left)];
  if (a.days_left >= 0 && a.projected_score !== null) parts.push(t.projected(score(a.projected_score)));
  return parts.join(" · ");
}

function goalMovement(goal) {
  const r = goal.activity;
  if (!r) return t.noRepo;
  if (!r.commits) return t.noCommits;
  if (goal.assessment.days_left < 0) return t.commitsCycle(r.commits);
  const midnight = new Date().setHours(0, 0, 0, 0);
  return `${t.commitsWeek(r.commits_last_7_days)}, ${t.lastCommit(Math.ceil((midnight - r.last_commit_ms) / DAY))}`;
}

// Where it is and where it has to get, each with its name.
function krEnds(kr, now, goalLabel) {
  const [code, rest] = currencyOf(kr) || [];
  const manual = !code && kr.unit !== "%";
  const show = (value) => esc(manual ? number(value) : amount({ ...kr, unit: code || "%" }, value));
  const unit = manual ? kr.unit : rest;
  return `<span class="kr-ends"><span><em>${esc(t.krNow)}</em><b>${show(now.current)}</b></span><span><em>${esc(goalLabel || t.krGoal)}</em><b>${show(kr.target)}${unit ? ` <small>${esc(unit)}</small>` : ""}</b></span></span>`;
}

function krLine(kr, now, mark, goalLabel) {
  return `<span class="kr">
    <span class="kr-name">${esc(krName(kr))}</span>
    ${krEnds(kr, now, goalLabel)}
    ${scoreBar(now.score, now.status, mark)}
  </span>`;
}

// The lines of the key results, in order. The first one is the number of the
// goal: the only one shown until they ask for the rest.
function krLines(goal, goalLabel) {
  const a = goal.assessment;
  const live = goal.state === "active" && a.days_left >= 0;
  return goal.key_results.map((kr, i) => krLine(kr, a.key_results[i], live && kr.kind !== "rate" ? a.success * a.time_gone : 0, goalLabel));
}

// Initiatives written as "Hito marzo: …" are the milestones of the goal.
function milestone(step) {
  const [, when, what] = step.title.match(/^(?:hito|milestone)\s+([^:]{2,30}):\s*(.+)$/i) || [];
  return what ? { when, what: what[0].toUpperCase() + what.slice(1) } : null;
}

function nextMilestone(goal) {
  const next = goal.initiatives.filter((m) => !m.done_on).map(milestone).find(Boolean);
  return next ? `<span class="goal-next"><em>${esc(t.nextMilestone(next.when))}</em>${esc(next.what)}</span>` : "";
}

// The task to do next: the first one still open that is not a milestone.
const nextTask = (goal) => goal.initiatives.findIndex((m) => !m.done_on && !milestone(m));

// A task to tick outside the dialog, with what it is for.
function taskRow(goal, index, note) {
  const task = goal.initiatives[index];
  return `<label class="task${task.done_on ? " is-done" : ""}"><input type="checkbox" data-task="${index}" data-of="${esc(goal.id)}" ${task.done_on ? "checked" : ""}><span>${note}<b>${esc(task.title)}</b></span></label>`;
}

// What can be done today: the next step of a few goals. The ones worked on
// longest ago go first, so every goal gets its turn; money breaks a tie.
const TODAY_TASKS = 3;
function todaySection(goals) {
  const { today } = state.goals;
  const done = goals.flatMap((goal) => goal.initiatives.map((m, i) => (m.done_on === today && !milestone(m) ? [goal, i] : null)).filter(Boolean));
  const lastDone = (goal) => goal.initiatives.map((m) => m.done_on || "").sort().at(-1) || "";
  const weight = (goal) => (goal.area === "money" ? 0 : currencyOf(goal.key_results[0]) ? 1 : 2);
  const open = goals
    .filter((goal) => nextTask(goal) >= 0)
    .sort((a, b) => lastDone(a).localeCompare(lastDone(b)) || weight(a) - weight(b))
    .slice(0, Math.max(0, TODAY_TASKS - done.length))
    .map((goal) => [goal, nextTask(goal)]);
  const rows = [...open, ...done].map(([goal, i]) => taskRow(goal, i, `<em>${esc(goal.title)}</em>`)).join("");
  const note = open.length ? t.todayNote : done.length ? t.todayDone : t.todayNone;
  return `<section class="today"><h3>${esc(t.todayTitle)}</h3><p>${esc(note)}</p>${rows}</section>`;
}

// The traffic light of all the goals: how many there are of each colour.
function lights(goals) {
  const count = (...list) => goals.filter((g) => list.includes(g.assessment.status)).length;
  const counts = [["on_track", count("on_track", "reached")], ["behind", count("behind")], ["at_risk", count("at_risk", "missed")]];
  const started = counts.some(([, n]) => n);
  const first = goals.map((g) => g.start).sort()[0];
  return `<div class="lights${started ? "" : " is-off"}">${counts.map(([status, n]) => `<span data-status="${status}"${n ? "" : ' class="is-none"'}><i></i>${started ? `<b>${n}</b> ` : ""}${esc(t.goalStatus[status])}</span>`).join("")}${started ? "" : `<p>${esc(t.lightsStart(niceDate(first)))}</p>`}</div>`;
}

function goalRow(goal, lead) {
  const a = goal.assessment;
  const active = goal.state === "active";
  const waiting = a.status === "not_started";
  const due = active && (a.advice.includes("grade_it") ? t.gradeDue : a.check_in_due ? t.checkInDue : "");
  // The whole card opens the goal, except its next step, which can be ticked.
  return `<div class="goal${lead ? " is-lead" : ""}" data-goal="${esc(goal.id)}"${goal.area ? ` style="--tone: var(${AREA_LOOK[goal.area][0]})"` : ""}>
    <span class="goal-top"><button type="button" class="goal-name"><em>${esc(about(goal))}</em><b>${esc(goal.title)}</b></button>${active && waiting ? "" : pill(goal)}</span>
    ${active ? `${krLines(goal)[0]}
    ${nextMilestone(goal)}
    ${nextTask(goal) < 0 ? "" : taskRow(goal, nextTask(goal), `<em>${esc(t.nextTask)}</em>`)}
    ${waiting ? "" : `<span class="goal-line muted"><span>${esc(t.daysLeft(a.days_left))}</span>${due ? `<span class="goal-due">${esc(due)}</span>` : ""}</span>`}` : ""}
  </div>`;
}

const goalPart = (goal) => (goal.area === "money" ? "money" : !goal.area || goal.area === "projects" ? "work" : "personal");
const PART_AREAS = { money: ["money"], work: ["projects"], personal: ["spiritual", "health", "family", "learning", "rest"] };

// One of the three parts. The plan of the year goes in their own words
// where there is no goal yet, and always in the personal part: habits are
// there and nowhere else.
function goalSection(part, goals) {
  const own = goals.filter((goal) => goalPart(goal) === part);
  const wanted = own.length && part !== "personal" ? [] : PART_AREAS[part].filter((key) => savedYear()?.areas?.[key] && !own.some((goal) => goal.title === savedYear().areas[key]));
  if (!own.length && !wanted.length) return "";
  const lead = wanted.map((key) => `<p>${areaIcon(key)}<span><b>${esc(t.areas[key])}</b>${esc(savedYear().areas[key])}</span></p>`).join("");
  return `<section class="goal-part"><h3>${esc(t.goalParts[part])}</h3>${lead}
    ${own.length ? `<div class="goals">${own.map((goal, i) => goalRow(goal, part === "money" && i === 0)).join("")}</div>` : ""}</section>`;
}

function renderGoals(reply) {
  state.goals = reply;
  renderYearCard();
  const active = reply.goals.filter((g) => g.state === "active");
  const closed = reply.goals.filter((g) => g.state !== "active").sort((a, b) => b.due.localeCompare(a.due));
  // What needs attention first, then what brings money, then what ends sooner.
  const pays = (g) => Boolean(currencyOf(g.key_results[0]));
  const order = ["missed", "at_risk", "behind", "on_track", "reached", "not_started"];
  active.sort((a, b) => order.indexOf(a.assessment.status) - order.indexOf(b.assessment.status) || pays(b) - pays(a) || a.due.localeCompare(b.due));
  $("goal-new").hidden = !reply.goals.length;
  // With goals under way the numbers go first and the plan after them.
  const place = active.length ? "nextElementSibling" : "previousElementSibling";
  if ($("goals-body")[place] !== yearCard) $("goals-body")[active.length ? "after" : "before"](yearCard);
  const open = $("goals-body").querySelector("details")?.open;
  $("goals-body").innerHTML = reply.goals.length
    ? `${active.length ? lights(active) + todaySection(active) + Object.keys(PART_AREAS).map((part) => goalSection(part, active)).join("") : ""}
       ${active.length > 5 ? `<p class="hint goals-many">${esc(t.goalsTooMany(active.length))}</p>` : ""}
       ${closed.length ? `<details class="manual"${open ? " open" : ""}><summary>${esc(t.closedGoals(closed.length))}</summary><div class="goals">${closed.map((goal) => goalRow(goal)).join("")}</div></details>` : ""}`
    : `<div class="clients-empty"><p class="hint">${esc(t.goalsEmpty)}</p><button class="primary-btn" data-new-goal>${esc(t.goalNew)}</button></div>`;
  if (goalDialog.open && !goalView.draft) renderGoalDialog();
}

// ---------- Dialog ----------

function renderGoalDialog() {
  const goal = findGoal();
  if (!goal && goalView.id) return goalDialog.close();
  const { draft } = goalView;
  $("goal-heading").textContent = !draft ? goal.title : goal ? t.goalEdit : t.goalNew;
  $("goal-sub").textContent = !draft ? about(goal) : "";
  $("goal-content").innerHTML = draft ? goalForm(draft) : goalDetail(goal);
  if (draft) syncForm();
}

function checkInForm(goal) {
  const rows = goal.key_results
    .map((kr, i) => {
      const now = goal.assessment.key_results[i];
      const options = Array.from({ length: 10 }, (_, n) => n + 1);
      return `<div class="checkin-kr" data-id="${esc(kr.id)}"><span>${esc(krName(kr))}</span>
        ${kr.kind === "manual" ? `<input name="value" type="number" step="any" aria-label="${esc(t.checkinValue)}" placeholder="${esc(number(now.current))}">` : `<em>${esc(amount(kr, now.current))}</em>`}
        <select name="confidence" title="${esc(t.confidenceHint)}" aria-label="${esc(t.confidence)}"><option value="">${esc(t.confidence)}</option>${options.map((n) => `<option value="${n}" ${n === now.confidence ? "selected" : ""}>${n}/10</option>`).join("")}</select></div>`;
    })
    .join("");
  return `<form id="checkin-form" class="checkin-form">${rows}
    <input name="note" placeholder="${esc(t.checkinHint)}">
    <div class="add-row"><input name="next" class="grow" placeholder="${esc(t.nextHint)}"><button class="ghost-btn">${esc(t.checkinSave)}</button></div></form>`;
}

function checkInEntry(goal, entry) {
  const updates = entry.updates
    .map((u) => {
      const kr = goal.key_results.find((k) => k.id === u.key_result);
      // A key result may have been removed since.
      if (!kr) return "";
      const parts = [u.value !== null ? amount(kr, u.value) : "", u.confidence ? `${t.confidence.toLowerCase()} ${u.confidence}/10` : ""].filter(Boolean);
      return `<li>${esc(krName(kr))}: ${esc(parts.join(", "))}</li>`;
    })
    .join("");
  return `<div class="checkin"><div class="checkin-head"><b>${esc(niceDate(entry.date))}</b>${entry.by_assistant ? `<em class="tag">${esc(t.byAssistant)}</em>` : ""}</div>
    ${updates ? `<ul>${updates}</ul>` : ""}${entry.note ? `<p>${esc(entry.note)}</p>` : ""}${entry.next_step ? `<p><b>${esc(t.nextStep)}:</b> ${esc(entry.next_step)}</p>` : ""}</div>`;
}

// One bar per week, against the score it needs to succeed.
function weekBars(goal) {
  if (!goal.history?.length) return "";
  const bars = goal.history
    .map((w) => `<span title="${esc(t.weekScore(niceDate(w.week), score(w.score)))}"><i style="height:${Math.max(3, w.score * 100).toFixed(1)}%"></i></span>`)
    .join("");
  const [last] = goal.history.slice(-1);
  return `<section class="conn"><h3>${esc(t.weeksTitle)}</h3><p>${esc(t.weeksNote)}</p>
    <div class="weeks" role="img" aria-label="${esc(goal.history.map((w) => t.weekScore(niceDate(w.week), score(w.score))).join(". "))}">${bars}<b style="bottom:${goal.assessment.success * 100}%"></b></div>
    <p>${esc(t.weekScore(niceDate(last.week), score(last.score)))}</p></section>`;
}

// A part of the dialog that opens when asked for. Empty ones are left out.
function fold(key, title, html, count) {
  if (!html) return "";
  return `<details class="fold" data-fold="${key}"${goalView.open.has(key) ? " open" : ""}><summary>${esc(title)}${count ? ` <em>${count}</em>` : ""}</summary><div>${html}</div></details>`;
}

function goalDetail(goal) {
  const a = goal.assessment;
  const client = state.goals.clients.find((c) => c.name === goal.client);
  const active = goal.state === "active";
  const grading = active && goalView.grading;
  const stepRow = (m, i) => `<label class="step${m.done_on ? " is-done" : ""}"><input type="checkbox" data-step="${i}" ${m.done_on ? "checked" : ""} ${active ? "" : "disabled"}><span>${milestone(m) ? `<b>${esc(milestone(m).when)}</b>${esc(milestone(m).what)}` : esc(m.title)}</span>${m.done_on ? `<em>${esc(niceDate(m.done_on))}</em>` : ""}</label>`;
  const stepRows = (marks) => goal.initiatives.map((m, i) => (Boolean(milestone(m)) === marks ? stepRow(m, i) : "")).join("");
  const next = nextTask(goal);
  const [main, ...others] = krLines(goal, t.krGoalBy(monthName(goal.due.slice(0, 7), true)));
  const repos = client
    ? client.repos
        .map((r) => `<div class="rule"><b title="${esc(r.path)}">${esc(r.name)}</b><span>${esc(r.error || r.path)}</span><button class="icon-btn" data-unlink="${esc(r.path)}" title="${esc(t.remove)}">${removeIcon}</button></div>`)
        .join("")
    : "";
  const commits = goal.recent_commits
    .map((c) => `<li><em>${esc(new Date(c.at_ms).toLocaleDateString(state.data.lang, { day: "numeric", month: "short" }))}</em>${esc(c.subject)}</li>`)
    .join("");
  const pace = a.status === "not_started" || a.days_left < 0 ? [goalPace(goal), t.successFrom(score(a.success))]
    : [t.timeGone(Math.round(a.time_gone * 100)), t.shouldBe(score(a.expected_score)), goalPace(goal), t.successFrom(score(a.success))];
  const learned = goal.closing && goal.closing.learned;
  // Only what they need today is in sight: the number, the next milestone
  // and the next task. The rest waits folded.
  return `
    <div class="goal-main">${main}${active ? nextMilestone(goal) : ""}
      <div class="goal-line muted"><span>${esc(active ? goalPace(goal) : `${t.goalState[goal.state]} · ${niceDate(goal.closing ? goal.closing.date : goal.due)} · ${score(a.score)}`)}</span>${active && a.status === "not_started" ? "" : pill(goal)}</div>
    </div>
    ${active && t.lightNote[a.status] ? `<div class="light-note" data-status="${a.status}"><p>${esc(t.lightNote[a.status])}</p>${a.status === "at_risk" ? `<button class="ghost-btn" data-edit>${esc(t.lightChange)}</button>` : ""}</div>` : ""}
    ${a.advice.includes("grade_it") ? `<p class="goal-advice">${esc(t.advice.grade_it)}</p>` : ""}
    ${learned ? `<section class="conn"><h3>${esc(t.learnedTitle)}</h3><p class="goal-learned">${esc(learned)}</p></section>` : ""}
    ${active ? `<section class="goal-now"><h3>${esc(t.doNow)}</h3>${next < 0 ? `<p class="hint">${esc(t.noTask)}</p>` : stepRow(goal.initiatives[next], next)}</section>
    ${goalView.open.has("checkin") ? checkInForm(goal) : `<button class="primary-btn goal-update" data-checkin>${esc(t.updateGoal)}</button>`}` : ""}
    <div class="folds">
      ${fold("milestones", t.milestonesTitle, stepRows(true) && `<div class="steps-list milestones">${stepRows(true)}</div>`)}
      ${fold("numbers", t.otherNumbers, others.length && `<div class="krs">${others.join("")}</div>`, others.length)}
      ${fold("steps", t.stepsTitle, stepRows(false) && `<div class="steps-list">${stepRows(false)}</div>`, goal.initiatives.filter((m) => !milestone(m)).length)}
      ${fold("history", t.historyTitle, goal.checkins.length + (goal.history?.length || 0) && `
        ${active && a.status !== "not_started" ? `<p class="hint">${esc(pace.join(" · "))}</p>` : ""}${weekBars(goal)}
        ${[...goal.checkins].reverse().map((entry) => checkInEntry(goal, entry)).join("")}`)}
      ${fold("why", t.whyTitle, goal.why && `<p class="goal-outcome">${esc(goal.why)}</p>`)}
      ${fold("more", t.moreTitle, `
        ${a.advice.filter((code) => code !== "grade_it").map((code) => `<p class="goal-advice">${esc(t.advice[code])}</p>`).join("")}
        <p class="hint">${esc(`${cycleName(goal)} · ${t.ambitions[goal.ambition]}, ${t.successFrom(score(a.success))}`)}</p>
        ${goal.area ? "" : `<section class="conn">
          <div class="conn-head"><h3>${esc(t.reposTitle(goal.client))}</h3>${client && !state.web ? `<button class="ghost-btn" data-link-repo>${esc(t.repoLink)}</button>` : ""}</div>
          <p>${esc(state.web ? t.webReposNote : t.reposNote)}</p>
          <div class="rule-list">${repos}</div>
          ${goal.activity ? `<p class="goal-moves">${esc(goalMovement(goal))}</p>` : ""}
          ${commits ? `<ul class="commits">${commits}</ul>` : ""}
        </section>`}
        ${active ? `<section class="conn"><h3>${esc(t.askTitle)}</h3>
          <div class="copy-row"><code id="goal-ask">${esc(t.askText(goal.title, about(goal)))}</code><button class="ghost-btn" data-copy-ask>${esc(t.copy)}</button></div></section>` : ""}`)}
    </div>
    ${grading ? `<form id="grade-form" class="conn client-edit goal-form"><h3>${esc(t.gradeTitle)}</h3>
      <p>${esc(t.gradeScore(score(a.score), score(a.success)))}</p>
      <label class="field"><span>${esc(t.learned)}</span><textarea name="learned" rows="3"></textarea></label>
      <div class="form-actions"><button class="primary-btn" value="done">${esc(t.gradeSave(score(a.score)))}</button><button class="ghost-btn" value="dropped">${esc(t.drop)}</button><button type="button" class="ghost-btn" data-grade="">${esc(t.cancel)}</button></div></form>` : `
    <div class="form-actions goal-actions">
      ${active
        ? `<button class="ghost-btn" data-edit>${esc(t.goalEdit)}</button><button class="ghost-btn" data-grade="1">${esc(t.gradeOpen)}</button>`
        : `<button class="primary-btn" data-reopen>${esc(t.reopen)}</button>`}
      <button class="ghost-btn goal-delete" data-delete>${esc(t.del)}</button>
    </div>`}`;
}

const field = (label, html, note) => `<label class="field"><span>${esc(label)}</span>${html}${note ? `<small>${esc(note)}</small>` : ""}</label>`;
const options = (pairs, chosen) => pairs.map(([value, label]) => `<option value="${esc(value)}" ${value === chosen ? "selected" : ""}>${esc(label)}</option>`).join("");
const newKeyResult = () => ({ id: "", title: "", kind: "manual", unit: "", from: 0, target: "" });

function newDraft({ title = "", area = null } = {}) {
  const [current, next] = state.goals.quarters;
  // With a month left there is no quarter to work on: plan the next one.
  const cycle = daysBetween(state.goals.today, current.due) >= 30 ? current : next;
  const client = state.goals.clients[0]?.name || "";
  if (!area && !client) area = "money";
  const first = !area || area === "money" ? { ...newKeyResult(), kind: "paid", unit: "ARS" } : newKeyResult();
  return { id: "", client: area ? "" : client, area, title, why: "", ambition: "aspirational", ...cycle, initiatives: [], key_results: [first, newKeyResult()] };
}

function krForm(kr, index, total) {
  const auto = kr.kind !== "manual";
  const currencies = [...new Set(["ARS", "USD", "EUR", ...(auto ? [kr.unit] : [])])].map((c) => [c, c]);
  return `<fieldset class="kr-edit" data-kr="${esc(kr.id)}">
    <div class="kr-head">${field(t.krKind, `<select name="kind">${options(Object.entries(t.krKinds), kr.kind)}</select>`)}
      ${total > 1 ? `<button type="button" class="icon-btn" data-remove-kr="${index}" title="${esc(t.remove)}">${removeIcon}</button>` : ""}</div>
    <div data-for="manual">${field(t.krName, `<input name="title" maxlength="120" value="${esc(kr.title)}" placeholder="${esc(t.krNameHint)}">`)}</div>
    <div class="measure-fields">
      <span data-for="paid rate">${field(t.currency, `<select name="currency">${options(currencies, auto ? kr.unit : "ARS")}</select>`)}</span>
      <span data-for="manual">${field(t.unit, `<input name="unit" value="${esc(auto ? "" : kr.unit)}" placeholder="${esc(t.unitHint)}">`)}</span>
      <span data-for="manual rate">${field(t.from, `<input name="from" type="number" step="any" value="${esc(String(kr.from))}">`)}</span>
      <span>${field(t.target, `<input name="target" type="number" step="any" required value="${esc(String(kr.target))}">`)}</span>
    </div>
    <div class="baseline"></div>
  </fieldset>`;
}

function goalForm(g) {
  // An OKR may belong to a client that was deleted since: keep it listed.
  const names = [...new Set([...state.goals.clients.map((c) => c.name), g.client].filter(Boolean))].map((n) => [`client:${n}`, n]);
  const place = g.area ? `area:${g.area}` : `client:${g.client}`;
  const areas = Object.entries(t.areas).map(([key, name]) => [`area:${key}`, name]);
  const key = (c) => `${c.start} ${c.due}`;
  const cycles = state.goals.quarters.map((q) => [key(q), cycleName(q)]);
  const known = !g.custom && cycles.some(([value]) => value === key(g));
  return `<form id="goal-form" class="client-edit goal-form">
    ${field(t.aboutField, `<select name="about"><optgroup label="${esc(t.areasGroup)}">${options(areas, place)}</optgroup>${names.length ? `<optgroup label="${esc(t.clientsGroup)}">${options(names, place)}</optgroup>` : ""}</select>`)}
    ${field(t.goalField, `<input name="objective" class="name" required maxlength="120" value="${esc(g.title)}" placeholder="${esc(t.goalFieldHint)}">`, t.goalFieldNote)}
    ${field(t.goalWhy, `<input name="why" value="${esc(g.why)}" placeholder="${esc(t.goalWhyHint)}">`)}
    <div class="field-pair">
      ${field(t.goalCycle, `<select name="cycle">${options([...cycles, ["", t.customCycle]], known ? key(g) : "")}</select>`)}
      ${field(t.ambition, `<select name="ambition">${options(Object.entries(t.ambitions), g.ambition)}</select>`)}
    </div>
    <div class="field-pair" id="cycle-dates">
      ${field(t.goalStart, `<input type="date" name="start" required value="${g.start}">`)}
      ${field(t.goalDue, `<input type="date" name="due" required value="${g.due}">`)}
    </div>
    <p class="hint" id="ambition-note"></p>
    <h3 class="sub">${esc(t.krTitle)}</h3><p class="hint">${esc(t.krNote)}</p>
    ${g.key_results.map((kr, i) => krForm(kr, i, g.key_results.length)).join("")}
    ${g.key_results.length < MAX_KEY_RESULTS ? `<button type="button" class="chip-btn" data-add-kr>${esc(t.krAdd)}</button>` : ""}
    ${field(t.goalSteps, `<textarea name="steps" rows="3" placeholder="${esc(t.goalStepsHint)}">${esc(g.initiatives.map((m) => m.title).join("\n"))}</textarea>`, t.goalStepsNote)}
    <div class="form-actions"><button class="primary-btn">${esc(t.goalSave)}</button><button type="button" class="ghost-btn" data-cancel>${esc(t.cancel)}</button></div>
  </form>`;
}

// What the form is about: an area of life or a client.
function formAbout() {
  const [kind, ...name] = $("goal-form").elements.about.value.split(":");
  return kind === "area" ? { area: name.join(":"), client: "" } : { area: null, client: name.join(":") };
}

const krBoxes = () => [...$("goal-form").querySelectorAll("[data-kr]")];
const input = (box, name) => box.querySelector(`[name="${name}"]`);

// What the form says now, as an OKR.
function readForm() {
  const form = $("goal-form").elements;
  const done = new Map(goalView.draft.initiatives.map((m) => [m.title, m.done_on]));
  return {
    id: goalView.id || "",
    ...formAbout(),
    title: form.objective.value,
    why: form.why.value,
    ambition: form.ambition.value,
    start: form.start.value,
    due: form.due.value,
    custom: !form.cycle.value,
    key_results: krBoxes().map((box) => {
      const kind = input(box, "kind").value;
      return {
        id: box.dataset.kr,
        title: input(box, "title").value,
        kind,
        unit: input(box, kind === "manual" ? "unit" : "currency").value,
        from: kind === "paid" ? 0 : Number(input(box, "from").value),
        target: input(box, "target").value,
      };
    }),
    initiatives: form.steps.value.split("\n").map((s) => s.trim()).filter(Boolean).map((title) => ({ title, done_on: done.get(title) || null })),
  };
}

// Two significant digits: a target is a round number.
function round(n) {
  const unit = 10 ** Math.max(0, Math.floor(Math.log10(n)) - 1);
  return Math.ceil(n / unit) * unit;
}

// Shows the fields each choice needs, and what the client gave lately next
// to a target well above it.
function syncForm() {
  const form = $("goal-form").elements;
  $("cycle-dates").hidden = Boolean(form.cycle.value);
  if (form.cycle.value) [form.start.value, form.due.value] = form.cycle.value.split(" ");
  $("ambition-note").textContent = t.ambitionNotes[form.ambition.value];
  const place = formAbout();
  const usage = place.area ? state.goals.baseline : state.goals.clients.find((c) => c.name === place.client)?.baseline;
  // Only money that comes in is measured on its own.
  const earns = !place.area || place.area === "money";
  const hints = t.areaHints[place.area] || [t.goalFieldHint, t.krNameHint, t.unitHint];
  form.objective.placeholder = hints[0];
  form.why.placeholder = place.area ? "" : t.goalWhyHint;
  const days = state.goals.baseline_days;
  const length = Math.max(1, daysBetween(form.start.value, form.due.value) || days);
  for (const box of krBoxes()) {
    const choice = input(box, "kind");
    if (!earns) choice.value = "manual";
    choice.closest(".field").hidden = !earns;
    for (const option of choice.options) option.textContent = (place.area && t.krKindsAll[option.value]) || t.krKinds[option.value];
    input(box, "title").placeholder = hints[1];
    input(box, "unit").placeholder = hints[2];
    const kind = choice.value;
    for (const part of box.querySelectorAll("[data-for]")) part.hidden = !part.dataset.for.split(" ").includes(kind);
    input(box, "title").required = kind === "manual";
    const hint = box.querySelector(".baseline");
    hint.innerHTML = "";
    if (kind === "manual") continue;
    const kr = { kind, unit: input(box, "currency").value };
    const list = usage ? usage[kind === "paid" ? "paid" : "per_hour"] : [];
    const now = (list.find((m) => m.currency === kr.unit) || { amount: 0 }).amount;
    const from = input(box, "from");
    // A rate starts from what the client pays today, unless they wrote it.
    if (kind === "rate" && !box.dataset.kr && !from.dataset.typed) from.value = Math.round(now);
    if (now <= 0) {
      hint.innerHTML = `<p class="hint">${esc(t.baselineNone(days))}</p>`;
      continue;
    }
    const pace = kind === "rate" ? now : (now / days) * length;
    const high = round(pace * (kind === "rate" ? 1.5 : 2));
    const text = kind === "rate" ? t.baselineRate(amount(kr, now), days) : t.baselineBuild(amount(kr, now), days, amount(kr, Math.round(pace)));
    hint.innerHTML = `<p class="hint">${esc(text)}</p><button type="button" class="chip-btn" data-aim="${high}">${esc(t.aimHigh(amount(kr, high)))}</button>`;
  }
}

async function goalCommand(command, args) {
  const error = $("goal-error");
  error.hidden = true;
  try {
    const reply = await invoke(command, args);
    goalsLoadedAt = Date.now();
    if (reply.saved_id) {
      goalView.id = reply.saved_id;
      goalView.draft = null;
    }
    if (command === "close_goal") goalView.grading = false;
    if (command === "check_in_goal") goalView.open.delete("checkin");
    renderGoals(reply);
  } catch (problem) {
    error.textContent = String(problem);
    error.hidden = false;
    error.scrollIntoView({ block: "nearest" });
  }
}

function openGoal(id, from) {
  goalView.id = id;
  goalView.draft = id ? null : newDraft(from);
  goalView.grading = false;
  goalView.open.clear();
  $("goal-error").hidden = true;
  renderGoalDialog();
  goalDialog.showModal();
}

// The list of clients may have just changed: ask for it again.
async function newGoal(from) {
  await loadGoals(true);
  if (state.goals) openGoal(null, from);
}

// Redraws the form with a key result more or less.
function editKeyResults(change) {
  goalView.draft = readForm();
  change(goalView.draft.key_results);
  renderGoalDialog();
}

$("goal-new").addEventListener("click", () => newGoal());
$("goals-body").addEventListener("click", (event) => {
  if (event.target.closest("[data-new-goal]")) return newGoal();
  if (event.target.closest(".task")) return;
  const row = event.target.closest("[data-goal]");
  if (row) openGoal(row.dataset.goal);
});
$("goals-body").addEventListener("change", async ({ target }) => {
  if (target.dataset.task === undefined) return;
  target.disabled = true;
  try {
    const reply = await invoke("set_initiative", { id: target.dataset.of, index: Number(target.dataset.task), done: target.checked });
    goalsLoadedAt = Date.now();
    renderGoals(reply);
  } catch (problem) {
    target.disabled = false;
    target.checked = !target.checked;
    toast(String(problem));
  }
});
$("goal-close").addEventListener("click", () => goalDialog.close());
clientsDialog.addEventListener("close", () => loadGoals(true));

goalDialog.addEventListener("click", async (event) => {
  if (event.target === goalDialog) {
    // A click outside does not throw away what is being written.
    if (!goalView.draft && !goalView.grading) goalDialog.close();
    return;
  }
  const button = event.target.closest("button");
  if (!button) return;
  const goal = findGoal();
  const id = goalView.id;
  const data = button.dataset;
  if ("aim" in data) {
    const target = input(button.closest("[data-kr]"), "target");
    target.value = data.aim;
    target.setCustomValidity("");
  } else if ("addKr" in data) {
    editKeyResults((list) => list.push(newKeyResult()));
    input(krBoxes().at(-1), "kind").focus();
  } else if ("removeKr" in data) editKeyResults((list) => list.splice(Number(data.removeKr), 1));
  else if ("cancel" in data) {
    if (!goal) return goalDialog.close();
    goalView.draft = null;
    renderGoalDialog();
  } else if ("edit" in data) {
    goalView.draft = structuredClone(goal);
    renderGoalDialog();
  } else if ("checkin" in data) {
    goalView.open.add("checkin");
    renderGoalDialog();
    $("checkin-form").querySelector("input, select").focus();
  } else if ("grade" in data) {
    goalView.grading = Boolean(data.grade);
    renderGoalDialog();
    if (goalView.grading) $("grade-form").elements.learned.focus();
  } else if ("reopen" in data) goalCommand("reopen_goal", { id });
  else if ("linkRepo" in data) {
    button.disabled = true;
    await goalCommand("link_repo", { client: goal.client });
    button.disabled = false;
  } else if ("unlink" in data) goalCommand("unlink_repo", { client: goal.client, path: data.unlink });
  else if ("copyAsk" in data) {
    await navigator.clipboard.writeText($("goal-ask").textContent);
    button.textContent = t.copied;
  } else if ("delete" in data) {
    if (!button.classList.contains("is-sure")) {
      button.classList.add("is-sure");
      button.textContent = t.delSure;
      return;
    }
    goalCommand("delete_goal", { id });
  }
});
// Drawing it again must not close what they opened.
goalDialog.addEventListener("toggle", ({ target }) => {
  if (target.dataset?.fold && target.isConnected) goalView.open[target.open ? "add" : "delete"](target.dataset.fold);
}, true);
goalDialog.addEventListener("input", (event) => {
  const box = event.target.closest("[data-kr]");
  if (!box) return;
  if (event.target.name === "from") event.target.dataset.typed = "1";
  input(box, "target").setCustomValidity("");
});
goalDialog.addEventListener("change", (event) => {
  const { name, dataset, checked } = event.target;
  if (dataset.step !== undefined) return goalCommand("set_initiative", { id: goalView.id, index: Number(dataset.step), done: checked });
  // Only for the fields it depends on: redrawing on any other would take the
  // "Aim high" button away from under a click.
  if (goalView.draft && ["about", "cycle", "ambition", "start", "due", "kind", "currency"].includes(name)) syncForm();
});
goalDialog.addEventListener("submit", (event) => {
  event.preventDefault();
  const form = event.target;
  const id = goalView.id;
  if (form.id === "checkin-form") {
    const updates = [...form.querySelectorAll("[data-id]")].map((row) => {
      const value = input(row, "value");
      return {
        key_result: row.dataset.id,
        value: value && value.value !== "" ? Number(value.value) : null,
        confidence: Number(input(row, "confidence").value) || null,
      };
    });
    const entry = { note: form.elements.note.value, next_step: form.elements.next.value, updates };
    if (!entry.note.trim() && !entry.next_step.trim() && updates.every((u) => u.value === null && u.confidence === null)) return;
    return goalCommand("check_in_goal", { id, entry });
  }
  if (form.id === "grade-form") {
    return goalCommand("close_goal", { id, value: event.submitter?.value || "done", learned: form.elements.learned.value });
  }
  const { custom, ...goal } = readForm();
  goal.key_results.forEach((kr, i) => {
    kr.target = Number(kr.target);
    const wrong = kr.kind === "manual" ? kr.target === kr.from : kr.target <= kr.from;
    if (wrong) input(krBoxes()[i], "target").setCustomValidity(t.targetLow);
  });
  if (form.reportValidity()) goalCommand("save_goal", { goal });
});
