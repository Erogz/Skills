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

  const ambient = document.getElementById("ambient");
  const motionToggle = document.querySelector("[data-motion-toggle]");

  if (ambient) {
    const palette = [
      [34, 211, 238],
      [56, 189, 248],
      [167, 139, 250],
      [34, 211, 238],
      [56, 189, 248],
      [167, 139, 250],
      [245, 158, 11],
      [251, 113, 133],
      [163, 230, 53],
    ];
    let seed = 0x2f6e2b1;
    const next = () => {
      seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
      return seed / 4294967296;
    };
    const rgba = (color, alpha) => `rgba(${color[0]}, ${color[1]}, ${color[2]}, ${alpha.toFixed(3)})`;
    const pickColor = () => palette[Math.floor(next() * palette.length)];
    const fragment = document.createDocumentFragment();

    function addParticle(className, settings) {
      const el = document.createElement("i");
      el.className = `fx ${className}`;
      el.style.left = `${(3 + next() * 94).toFixed(2)}%`;
      el.style.top = `${(4 + next() * 92).toFixed(2)}%`;
      el.style.setProperty("--fx", rgba(settings.color, settings.alpha));
      el.style.setProperty("--size", `${settings.size.toFixed(2)}px`);
      el.style.setProperty("--dur", `${settings.duration.toFixed(2)}s`);
      el.style.setProperty("--delay", `${(-next() * settings.duration).toFixed(2)}s`);
      el.style.setProperty("--rise", `${(-settings.rise).toFixed(1)}px`);
      el.style.setProperty("--drift", `${settings.drift.toFixed(1)}px`);
      fragment.appendChild(el);
    }

    for (let i = 0; i < 24; i += 1) {
      addParticle("fx-mote", {
        color: pickColor(),
        alpha: 0.34 + next() * 0.26,
        size: 2 + next() * 3.2,
        duration: 8.2 + next() * 8.6,
        rise: 26 + next() * 56,
        drift: -12 + next() * 28,
      });
    }

    for (let i = 0; i < 11; i += 1) {
      addParticle("fx-spark", {
        color: pickColor(),
        alpha: 0.5 + next() * 0.36,
        size: 6 + next() * 7,
        duration: 4.8 + next() * 3.4,
        rise: 4 + next() * 12,
        drift: -10 + next() * 20,
      });
    }

    for (let i = 0; i < 7; i += 1) {
      addParticle("fx-bokeh", {
        color: pickColor(),
        alpha: 0.035 + next() * 0.04,
        size: 56 + next() * 80,
        duration: 17 + next() * 11,
        rise: 18 + next() * 30,
        drift: -24 + next() * 48,
      });
    }

    ambient.appendChild(fragment);
  }

  if (motionToggle) {
    const label = motionToggle.querySelector(".motion-toggle-label");
    const iconUse = motionToggle.querySelector("use");

    function setPaused(paused) {
      document.body.classList.toggle("motion-paused", paused);
      motionToggle.classList.toggle("is-paused", paused);
      if (label) label.textContent = paused ? "Resume motion" : "Pause motion";
      if (iconUse) iconUse.setAttribute("href", paused ? "#i-play" : "#i-pause");
      motionToggle.setAttribute(
        "aria-label",
        paused ? "Resume ambient motion" : "Pause ambient motion"
      );
    }

    motionToggle.addEventListener("click", () => {
      const paused = !document.body.classList.contains("motion-paused");
      setPaused(paused);
      announce(paused ? "Ambient motion paused." : "Ambient motion resumed.");
    });
  }

  document.addEventListener("visibilitychange", () => {
    document.body.classList.toggle("motion-hidden", document.hidden);
  });
  if (document.hidden) document.body.classList.add("motion-hidden");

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
