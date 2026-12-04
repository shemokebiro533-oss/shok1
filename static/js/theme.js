(function () {
  const STORAGE_KEY = "theme";
  const META_LIGHT = "#FFFFFF";
  const META_DARK = "#0F1512";

  function getTheme() {
    return document.documentElement.dataset.theme || "light";
  }

  function updateMeta(theme) {
    const meta = document.getElementById("meta-theme-color");
    if (meta) meta.setAttribute("content", theme === "dark" ? META_DARK : META_LIGHT);
  }

  function updateToggle(theme) {
    const btn = document.querySelector(".theme-toggle");
    if (!btn) return;
    const isDark = theme === "dark";
    btn.setAttribute("aria-pressed", isDark ? "true" : "false");
    btn.setAttribute("aria-label", isDark ? "Switch to light theme" : "Switch to dark theme");
    const ann = btn.querySelector("[data-theme-announce]");
    if (ann) ann.textContent = isDark ? "Dark theme on" : "Light theme on";
  }

  function setTheme(theme, persist) {
    document.documentElement.dataset.theme = theme;
    if (persist) {
      try { localStorage.setItem(STORAGE_KEY, theme); } catch (e) { /* ignore */ }
    }
    updateMeta(theme);
    updateToggle(theme);
  }

  function init() {
    // Reflect saved theme on toggle
    updateMeta(getTheme());
    updateToggle(getTheme());

    // Mark theme-ready so transitions apply after first paint
    requestAnimationFrame(() => document.documentElement.classList.add("theme-ready"));

    const btn = document.querySelector(".theme-toggle");
    if (btn) {
      btn.addEventListener("click", () => {
        const next = getTheme() === "dark" ? "light" : "dark";
        if (document.startViewTransition) {
          document.startViewTransition(() => setTheme(next, true));
        } else {
          setTheme(next, true);
        }
      });
    }

    // Follow system changes if no manual override
    try {
      const mq = matchMedia("(prefers-color-scheme: dark)");
      mq.addEventListener("change", (e) => {
        if (!localStorage.getItem(STORAGE_KEY)) {
          setTheme(e.matches ? "dark" : "light", false);
        }
      });
    } catch (e) { /* ignore */ }

    // Cross-tab sync
    window.addEventListener("storage", (e) => {
      if (e.key === STORAGE_KEY && e.newValue) {
        setTheme(e.newValue, false);
      }
    });
  }

  window.getTheme = getTheme;
  window.setTheme = setTheme;

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();