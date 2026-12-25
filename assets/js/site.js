(function () {
  var root = document.documentElement;
  var button = document.querySelector("[data-theme-toggle]");
  if (!button) return;

  var system = window.matchMedia("(prefers-color-scheme: dark)");
  var label = button.querySelector("[data-theme-label]");

  function savedTheme() {
    try {
      var value = window.localStorage.getItem("drycc-theme");
      return value === "light" || value === "dark" ? value : null;
    } catch (error) {
      return null;
    }
  }

  function syncControl(theme) {
    button.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    label.textContent =
      theme === "dark" ? button.dataset.labelLight : button.dataset.labelDark;
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    syncControl(theme);
  }

  syncControl(root.getAttribute("data-theme") === "dark" ? "dark" : "light");

  button.addEventListener("click", function () {
    var theme = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(theme);
    try {
      window.localStorage.setItem("drycc-theme", theme);
    } catch (error) {
      // The selected theme still applies when storage is unavailable.
    }
  });

  function followSystem(event) {
    if (!savedTheme()) applyTheme(event.matches ? "dark" : "light");
  }

  if (typeof system.addEventListener === "function") {
    system.addEventListener("change", followSystem);
  } else if (typeof system.addListener === "function") {
    system.addListener(followSystem);
  }
})();
