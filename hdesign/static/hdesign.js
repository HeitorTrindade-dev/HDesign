/* HDesign — Tiny zero-dependency helper for Theme, Native Dialog, Tabs & HTMX Toasts */
(function () {
  const STORAGE_KEY = "hdesign-theme";

  function applyTheme(theme) {
    const root = document.documentElement;
    root.classList.remove("dark", "light");
    root.classList.add(theme);
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch (_) {}
  }

  // Restore saved theme (defaults to dark)
  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved === "light" || saved === "dark") applyTheme(saved);
  } catch (_) {}

  window.HDesign = {
    toggleTheme() {
      const isDark = document.documentElement.classList.contains("dark");
      applyTheme(isDark ? "light" : "dark");
    },

    openDialog(id) {
      const el = document.getElementById(id);
      if (el && typeof el.showModal === "function") el.showModal();
    },

    closeDialog(id) {
      const el = document.getElementById(id);
      if (el && el.open) el.close();
    },

    toast({ title, description = "", variant = "accent" }) {
      const container = document.getElementById("hd-toast-container");
      if (!container) return;
      const el = document.createElement("div");
      el.className = `hd-toast hd-toast-${variant}`;
      el.setAttribute("role", "status");
      el.innerHTML = `
        <div>
          <div class="hd-toast-title"></div>
          ${description ? '<div class="hd-toast-desc"></div>' : ""}
        </div>
        <button type="button" class="hd-btn hd-btn-ghost hd-btn-sm" aria-label="Fechar" style="height:1.5rem;padding:0 0.35rem;">&times;</button>
      `;
      el.querySelector(".hd-toast-title").textContent = title;
      if (description) el.querySelector(".hd-toast-desc").textContent = description;
      el.querySelector("button").addEventListener("click", () => el.remove());
      container.appendChild(el);
      setTimeout(() => el.remove(), 3600);
    },

    copyToken(cssVar) {
      const text = `var(${cssVar})`;
      navigator.clipboard?.writeText(text).then(
        () => window.HDesign.toast({ title: "Token copiado", description: text, variant: "success" }),
        () => window.HDesign.toast({ title: "Copie manualmente", description: text, variant: "danger" })
      );
    },

    selectTab(group, tabName) {
      document.querySelectorAll(`[data-tab-group="${group}"]`).forEach((btn) => {
        btn.setAttribute("aria-selected", btn.dataset.tab === tabName ? "true" : "false");
      });
      document.querySelectorAll(`[data-panel-group="${group}"]`).forEach((panel) => {
        panel.hidden = panel.dataset.panel !== tabName;
      });
    },
  };

  // Backdrop click light-dismiss for native <dialog class="hd-dialog">
  document.addEventListener("click", (e) => {
    if (e.target instanceof HTMLDialogElement && e.target.classList.contains("hd-dialog")) {
      e.target.close();
    }
  });

  // Listen for HTMX server-triggered toasts via HX-Trigger: {"hd-toast": {"title": "...", "variant": "success"}}
  document.body?.addEventListener("hd-toast", (e) => {
    if (e.detail) window.HDesign.toast(e.detail);
  });
})();
