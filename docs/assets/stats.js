// A headline number counts up again when somebody points at it.
const still = matchMedia("(prefers-reduced-motion: reduce)");
for (const link of document.querySelectorAll(".stats a")) {
  const number = link.querySelector("strong");
  const final = number.dataset.value;
  const target = Number(final.replaceAll(",", ""));
  const digits = final.split(".")[1]?.length ?? 0;
  const format = new Intl.NumberFormat("en-US", { minimumFractionDigits: digits, maximumFractionDigits: digits });
  let frame = 0;
  const run = () => {
    if (still.matches || !Number.isFinite(target)) return;
    cancelAnimationFrame(frame);
    const start = performance.now();
    const step = (now) => {
      const part = Math.min(1, Math.max(0, now - start) / 700);
      number.textContent = part < 1 ? format.format(target * (1 - (1 - part) ** 3)) : final;
      if (part < 1) frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
  };
  link.addEventListener("pointerenter", run);
  link.addEventListener("focus", () => { if (link.matches(":focus-visible")) run(); });
}
