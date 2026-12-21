// The hourly rate calculator of /calculadora-tarifa-freelance/.
//
//   to bill in a year = (take-home + costs) × 12 × (1 + margin) ÷ (1 − taxes)
//   hours one can charge = hours a week × weeks worked × share that is billable
//   rate = to bill in a year ÷ hours one can charge
//
// Nothing typed here leaves the page.
const form = document.getElementById("calc");
if (form) {
  const show = (id, text) => { document.getElementById(id).textContent = text; };
  const project = document.getElementById("calc-project-hours");
  const number = (field, most) => {
    const value = parseFloat(String(field.value).replace(",", "."));
    return Math.min(most, Math.max(0, Number.isFinite(value) ? value : 0));
  };

  function compute() {
    const symbol = form.elements.currency.value;
    // Small amounts, as an hour in dollars, keep their cents.
    const cents = (amount) => (amount < 1000 ? 2 : 0);
    const money = (amount) => symbol + " " + amount.toLocaleString("es-AR", { minimumFractionDigits: cents(amount), maximumFractionDigits: cents(amount) });
    const net = number(form.elements.net, Infinity);
    const costs = number(form.elements.costs, Infinity);
    const taxes = number(form.elements.tax, 95) / 100;
    const hours = number(form.elements.hours, 168);
    const off = number(form.elements.off, 52);
    const billable = number(form.elements.billable, 100) / 100;
    const margin = number(form.elements.margin, Infinity) / 100;

    const year = (net + costs) * 12 * (1 + margin) / (1 - taxes);
    const worked = hours * (52 - off);
    const charged = worked * billable;
    const none = "—";
    if (!(charged > 0) || !(year > 0)) {
      for (const id of ["calc-rate", "calc-month", "calc-year", "calc-hours", "calc-naive", "calc-project"]) show(id, none);
      return;
    }
    const rate = year / charged;
    show("calc-rate", money(rate));
    show("calc-month", money(year / 12));
    show("calc-year", money(year));
    show("calc-hours", (charged / 12).toLocaleString("es-AR", { maximumFractionDigits: 0 }) + " h");
    // The usual mistake: what one wants a month divided by four full weeks.
    show("calc-naive", hours > 0 ? money((net + costs) / (hours * 4)) + " por hora" : none);
    show("calc-project", money(rate * number(project, Infinity)));
  }

  form.addEventListener("input", compute);
  project.addEventListener("input", compute);
  compute();
}
