(function() {
  // 1. Apply theme immediately to prevent flash
  try {
    var t = localStorage.getItem("theme");
    if (!t) t = matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    document.documentElement.dataset.theme = t;
  } catch (e) { /* ignore */ }

  // 2. Add the toggle button to the header
  document.addEventListener("DOMContentLoaded", function() {
    var branding = document.getElementById("branding");
    if (!branding) return;

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "theme-toggle";
    btn.style.marginLeft = "20px";
    btn.style.cursor = "pointer";
    btn.style.background = "var(--admin-surface)";
    btn.style.border = "1px solid var(--admin-border)";
    btn.style.borderRadius = "50%";
    btn.style.width = "32px";
    btn.style.height = "32px";
    btn.style.color = "var(--admin-text)";

    // Sun / Moon SVG
    btn.innerHTML = `
      <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="4"></circle>
        <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"></path>
      </svg>
    `;

    btn.addEventListener("click", function() {
      var isDark = document.documentElement.dataset.theme === "dark";
      var next = isDark ? "light" : "dark";
      document.documentElement.dataset.theme = next;
      localStorage.setItem("theme", next);
    });

    branding.appendChild(btn);
  });
})();