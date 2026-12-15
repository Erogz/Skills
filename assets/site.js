(() => {
  "use strict";

  const live = document.getElementById("live-region");
  let liveTimer = 0;

  function announce(message) {
    if (!live) return;
    window.clearTimeout(liveTimer);
    live.textContent = "";
    liveTimer = window.setTimeout(() => {
      live.textContent = message;
    }, 30);
  }

  function fallbackCopy(text) {
    const area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.top = "-1000px";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    area.setSelectionRange(0, text.length);
    let ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (error) {
      ok = false;
    }
    area.remove();
    return ok;
  }

  document.querySelectorAll("[data-copy]").forEach((button) => {
    const label = button.querySelector(".copy-label");
    let timer = 0;

    button.addEventListener("click", async () => {
      const source = document.getElementById(button.dataset.copy);
      if (!source) return;
      const text = source.textContent.replace(/^\s*\$\s*/, "").trim();
      let ok = false;

      if (navigator.clipboard && window.isSecureContext) {
        try {
          await navigator.clipboard.writeText(text);
          ok = true;
        } catch (error) {
          ok = false;
        }
      }
      if (!ok) ok = fallbackCopy(text);

      button.classList.toggle("is-copied", ok);
      button.classList.toggle("is-error", !ok);
      if (label) label.textContent = ok ? "Copied" : "Select and copy";
      announce(
        ok
          ? "Install command copied to clipboard."
          : "Copy failed. Select the command and press Control C."
      );

      window.clearTimeout(timer);
      timer = window.setTimeout(() => {
        button.classList.remove("is-copied", "is-error");
        if (label) label.textContent = "Copy";
      }, ok ? 2200 : 3600);
    });
  });

  const explorer = document.getElementById("explorer");
  if (!explorer) return;

  const tabs = Array.from(explorer.querySelectorAll('[role="tab"]'));
  const panels = tabs.map((tab) => document.getElementById(tab.getAttribute("aria-controls")));

  function select(index, moveFocus) {
    const target = (index + tabs.length) % tabs.length;
    tabs.forEach((tab, i) => {
      const on = i === target;
      tab.setAttribute("aria-selected", String(on));
      tab.tabIndex = on ? 0 : -1;
      if (panels[i]) panels[i].hidden = !on;
    });
    explorer.dataset.accent = tabs[target].dataset.accent || "cyan";
    if (moveFocus) tabs[target].focus();
  }

  tabs.forEach((tab, i) => {
    tab.addEventListener("click", () => select(i, false));
    tab.addEventListener("keydown", (event) => {
      let next = null;
      if (event.key === "ArrowDown" || event.key === "ArrowRight") next = i + 1;
      else if (event.key === "ArrowUp" || event.key === "ArrowLeft") next = i - 1;
      else if (event.key === "Home") next = 0;
      else if (event.key === "End") next = tabs.length - 1;
      if (next === null) return;
      event.preventDefault();
      select(next, true);
    });
  });

  const initial = tabs.findIndex((tab) => tab.getAttribute("aria-selected") === "true");
  select(initial < 0 ? 0 : initial, false);
})();
