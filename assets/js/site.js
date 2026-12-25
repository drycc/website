(function () {
  var root = document.documentElement;
  var button = document.querySelector('[data-theme-toggle]');
  if (!button) return;

  var system = window.matchMedia('(prefers-color-scheme: dark)');
  var label = button.querySelector('[data-theme-label]');

  function savedTheme() {
    try {
      var value = window.localStorage.getItem('drycc-theme');
      return value === 'light' || value === 'dark' ? value : null;
    } catch (error) {
      return null;
    }
  }

  function syncControl(theme) {
    button.setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
    label.textContent =
      theme === 'dark' ? button.dataset.labelLight : button.dataset.labelDark;
    button.setAttribute(
      'aria-label',
      label.textContent + ': ' + button.dataset.toggleLabel,
    );
  }

  function applyTheme(theme) {
    root.setAttribute('data-theme', theme);
    syncControl(theme);
  }

  syncControl(root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light');

  button.addEventListener('click', function () {
    var theme = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    applyTheme(theme);
    try {
      window.localStorage.setItem('drycc-theme', theme);
    } catch (error) {
      // The selected theme still applies when storage is unavailable.
    }
  });

  function followSystem(event) {
    if (!savedTheme()) applyTheme(event.matches ? 'dark' : 'light');
  }

  if (typeof system.addEventListener === 'function') {
    system.addEventListener('change', followSystem);
  } else if (typeof system.addListener === 'function') {
    system.addListener(followSystem);
  }
})();

(function () {
  var button = document.querySelector('[data-home-copy]');
  if (!button) return;

  var commands = Array.prototype.map
    .call(document.querySelectorAll('[data-home-command]'), function (element) {
      return element.textContent;
    })
    .join('\n');
  if (!commands) return;

  var status = document.querySelector('[data-home-copy-status]');
  button.hidden = false;

  function showResult(success) {
    if (!status) return;
    status.textContent = success
      ? button.dataset.copiedLabel
      : button.dataset.copyFailedLabel;
  }

  function fallbackCopy() {
    var textarea = document.createElement('textarea');
    textarea.value = commands;
    textarea.setAttribute('readonly', '');
    textarea.style.position = 'fixed';
    textarea.style.top = '0';
    textarea.style.left = '-9999px';
    document.body.appendChild(textarea);
    textarea.select();
    var copied = false;
    try {
      copied = document.execCommand('copy');
    } catch (error) {
      copied = false;
    }
    document.body.removeChild(textarea);
    button.focus();
    return copied;
  }

  button.addEventListener('click', function () {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(commands).then(
        function () {
          showResult(true);
        },
        function () {
          showResult(fallbackCopy());
        },
      );
    } else {
      showResult(fallbackCopy());
    }
  });
})();
