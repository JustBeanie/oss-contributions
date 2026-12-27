// Search and filter for the table of merged changes. Without this the whole table still shows.
const tools = document.querySelector(".ledger-tools");
const rows = [...document.querySelectorAll("#ledger tbody tr")];
if (tools) {
  const [search, project, count] = ["input", "select", "output"].map((tag) => tools.querySelector(tag));
  const show = () => {
    const words = search.value.toLowerCase().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const row of rows) {
      const text = row.textContent.toLowerCase();
      row.hidden = !(words.every((word) => text.includes(word)) && (!project.value || row.dataset.project === project.value));
      if (!row.hidden) shown += 1;
    }
    count.textContent = shown ? `${shown} of ${rows.length} changes` : "No changes match. Try fewer words.";
  };
  tools.addEventListener("input", show);
  tools.addEventListener("submit", (event) => event.preventDefault());
  tools.hidden = false;
  show();
}
