// Search, filter, sort and pages for the table of merged changes. Without this the whole table still shows.
const tools = document.querySelector(".ledger-tools");
const pages = document.querySelector(".ledger-pages");
const body = document.querySelector("#ledger tbody");
if (tools && pages && body) {
  const rows = [...body.rows]; // newest first
  const search = tools.querySelector("input");
  const { project, sort, rows: size } = tools.elements;
  const summary = pages.querySelector("output");
  const [previous, next] = pages.querySelectorAll("button");
  const changes = {};
  for (const row of rows) changes[row.dataset.project] = (changes[row.dataset.project] ?? 0) + 1;
  const name = (a, b) => a.dataset.project.localeCompare(b.dataset.project);
  const number = (a, b) => a.dataset.number - b.dataset.number;
  const orders = {
    newest: () => 0,
    oldest: (a, b) => rows.indexOf(b) - rows.indexOf(a),
    project: name,
    most: (a, b) => changes[b.dataset.project] - changes[a.dataset.project] || name(a, b),
    high: (a, b) => number(b, a) || name(a, b),
    low: (a, b) => number(a, b) || name(a, b),
  };
  let page = 0;

  const show = () => {
    const words = search.value.toLowerCase().split(/\s+/).filter(Boolean);
    const found = rows
      .filter((row) => {
        const text = row.textContent.toLowerCase();
        return (!project.value || row.dataset.project === project.value) && words.every((word) => text.includes(word));
      })
      .sort(orders[sort.value]);
    const step = Number(size.value);
    const last = Math.max(0, Math.ceil(found.length / step) - 1);
    page = Math.min(page, last);
    const start = page * step;
    const shown = found.slice(start, start + step);
    for (const row of rows) row.hidden = true;
    for (const row of shown) row.hidden = false;
    body.append(...found);
    summary.textContent = found.length
      ? `${start + 1} to ${start + shown.length} of ${found.length} changes`
      : "No changes match. Try fewer words.";
    previous.disabled = page === 0;
    next.disabled = page === last;
  };

  tools.addEventListener("input", () => { page = 0; show(); });
  tools.addEventListener("submit", (event) => event.preventDefault());
  previous.addEventListener("click", () => { page -= 1; show(); });
  next.addEventListener("click", () => { page += 1; show(); });
  tools.hidden = pages.hidden = false;
  show();
}
