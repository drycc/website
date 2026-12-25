(function () {
  var containers = document.querySelectorAll('[data-code-copy-container]');

  Array.prototype.forEach.call(containers, function (container) {
    var code = container.querySelector('pre > code');
    var button = container.querySelector('[data-code-copy]');
    var status = container.querySelector('[data-code-copy-status]');
    if (!code || !button) return;

    button.hidden = false;

    function showResult(success) {
      button.setAttribute('data-copy-state', success ? 'copied' : 'failed');
      if (status) {
        status.textContent = success
          ? button.dataset.copiedLabel
          : button.dataset.copyFailedLabel;
      }
    }

    function fallbackCopy(text) {
      var textarea = document.createElement('textarea');
      textarea.value = text;
      textarea.setAttribute('readonly', '');
      textarea.setAttribute('aria-hidden', 'true');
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
      var text = code.textContent;
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(
          function () {
            showResult(true);
          },
          function () {
            showResult(fallbackCopy(text));
          },
        );
      } else {
        showResult(fallbackCopy(text));
      }
    });
  });
})();
