(function () {
  var page = document.querySelector('[data-search-page]');
  if (!page) return;

  var form = page.querySelector('form[role="search"]');
  var input = page.querySelector('[data-search-input]');
  var results = page.querySelector('[data-search-results]');
  var loading = page.querySelector('[data-search-loading]');
  var empty = page.querySelector('[data-search-empty]');
  var error = page.querySelector('[data-search-error]');
  var enginePromise;
  var requestId = 0;

  function loadEngine() {
    if (!enginePromise) {
      var bundle = page.getAttribute('data-pagefind-bundle');
      var moduleURL = new URL(bundle + 'pagefind.js', window.location.origin);
      enginePromise = import(moduleURL.href).then(function (pagefind) {
        return pagefind.init().then(function () {
          return pagefind;
        });
      });
    }
    return enginePromise;
  }

  function renderResults(items) {
    var list = document.createElement('ol');
    list.className = 'search-result-list';

    items.forEach(function (item) {
      var entry = document.createElement('li');
      entry.className = 'search-result';
      entry.setAttribute('data-search-result', '');

      var heading = document.createElement('h2');
      var link = document.createElement('a');
      link.setAttribute('data-search-result-link', '');
      link.href = item.url;
      link.textContent = (item.meta && item.meta.title) || item.url;
      heading.appendChild(link);

      var snippet = document.createElement('p');
      snippet.setAttribute('data-search-snippet', '');
      snippet.innerHTML = item.excerpt;

      entry.appendChild(heading);
      entry.appendChild(snippet);
      list.appendChild(entry);
    });

    results.replaceChildren(list);
  }

  function runSearch(query) {
    query = query.trim();
    if (!query) return;

    var currentRequest = ++requestId;
    loading.hidden = false;
    empty.hidden = true;
    error.hidden = true;
    results.setAttribute('aria-busy', 'true');
    results.replaceChildren();

    loadEngine()
      .then(function (pagefind) {
        return pagefind.search(query);
      })
      .then(function (response) {
        return Promise.all(
          response.results.map(function (result) {
            return result.data();
          }),
        );
      })
      .then(function (items) {
        if (currentRequest !== requestId) return;
        if (items.length) {
          renderResults(items);
        } else {
          empty.hidden = false;
        }
      })
      .catch(function () {
        if (currentRequest !== requestId) return;
        enginePromise = null;
        error.hidden = false;
      })
      .finally(function () {
        if (currentRequest !== requestId) return;
        loading.hidden = true;
        results.setAttribute('aria-busy', 'false');
      });
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    runSearch(input.value);
  });
})();
