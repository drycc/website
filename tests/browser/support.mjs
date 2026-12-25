import { expect } from '@playwright/test';

const LOCAL_ORIGIN = 'http://127.0.0.1:1313';

export function trackExternalRequests(page) {
  const requests = [];
  page.on('request', (request) => {
    const url = new URL(request.url());
    if (
      ['http:', 'https:'].includes(url.protocol) &&
      url.origin !== LOCAL_ORIGIN
    ) {
      requests.push(request.url());
    }
  });
  return requests;
}

export async function searchWithKeyboard(page, path, query) {
  await page.goto(path);
  const input = page.locator('[data-search-input]');
  await input.fill(query);
  await input.press('Enter');
  const results = page.locator('[data-search-result]');
  await expect(results.first()).toBeVisible();
  await expect(page.locator('[data-search-loading]')).toBeHidden();
  return results;
}

export async function resultPaths(results) {
  return results
    .locator('[data-search-result-link]')
    .evaluateAll(
      (links, origin) =>
        links.map((link) => new URL(link.href, origin).pathname),
      LOCAL_ORIGIN,
    );
}

export function expectOnlyLocale(paths, locale) {
  if (locale === 'zh-cn') {
    expect(paths.length).toBeGreaterThan(0);
    for (const path of paths) expect(path.startsWith('/zh-cn/')).toBe(true);
  } else {
    for (const path of paths) expect(path.includes('/zh-cn/')).toBe(false);
  }
  for (const path of paths) {
    expect(path).not.toContain('-print/');
    expect(path).not.toContain('/search/');
    expect(path).not.toContain('/404.html');
  }
}
