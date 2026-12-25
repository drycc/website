import { expect } from '@playwright/test';

const LOCAL_ORIGIN = 'http://127.0.0.1:1313';

export const THEMES = ['light', 'dark'];
export const VIEWPORT_WIDTHS = [360, 768, 1024, 1440];

export const PAGE_FIXTURES = [
  { id: 'home-en', path: '/', kind: 'home' },
  { id: 'home-zh-cn', path: '/zh-cn/', kind: 'home' },
  {
    id: 'docs-en',
    path: '/docs/quickstart/install-cli-tools/',
    kind: 'docs',
    chroma: true,
  },
  {
    id: 'docs-zh-cn',
    path: '/zh-cn/docs/quickstart/install-cli-tools/',
    kind: 'docs',
    chroma: true,
  },
  {
    id: 'architecture-en',
    path: '/docs/understanding-workflow/architecture/',
    kind: 'docs',
    images: true,
  },
  {
    id: 'architecture-zh-cn',
    path: '/zh-cn/docs/understanding-workflow/architecture/',
    kind: 'docs',
    images: true,
  },
  {
    id: 'api-en',
    path: '/docs/reference-guide/controller-api-v2-3/',
    kind: 'docs',
  },
  {
    id: 'api-zh-cn',
    path: '/zh-cn/docs/reference-guide/controller-api-v2-3/',
    kind: 'docs',
  },
  { id: 'blog-en', path: '/blog/', kind: 'blog' },
  { id: 'blog-zh-cn', path: '/zh-cn/blog/', kind: 'blog' },
  { id: 'releases-en', path: '/blog/releases/', kind: 'releases' },
  {
    id: 'releases-zh-cn',
    path: '/zh-cn/blog/releases/',
    kind: 'releases',
  },
  { id: 'community-en', path: '/community/', kind: 'community' },
  {
    id: 'community-zh-cn',
    path: '/zh-cn/community/',
    kind: 'community',
  },
  { id: 'search-en', path: '/search/', kind: 'search' },
  { id: 'search-zh-cn', path: '/zh-cn/search/', kind: 'search' },
  { id: '404-en', path: '/404.html', kind: '404' },
  { id: '404-zh-cn', path: '/zh-cn/404.html', kind: '404' },
];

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

export async function trackRuntime(page) {
  const runtime = {
    consoleErrors: [],
    externalRequests: [],
    pageErrors: [],
  };

  page.on('console', (message) => {
    if (message.type() === 'error') runtime.consoleErrors.push(message.text());
  });
  page.on('pageerror', (error) => runtime.pageErrors.push(error.message));
  page.on('request', (request) => {
    const url = new URL(request.url());
    if (
      ['http:', 'https:'].includes(url.protocol) &&
      url.origin !== LOCAL_ORIGIN
    ) {
      runtime.externalRequests.push(request.url());
    }
  });
  await page.route('**/*', async (route) => {
    const url = new URL(route.request().url());
    if (
      ['http:', 'https:'].includes(url.protocol) &&
      url.origin !== LOCAL_ORIGIN
    ) {
      await route.abort();
      return;
    }
    await route.continue();
  });
  return runtime;
}

export function expectRuntimeClean(runtime) {
  expect(runtime.consoleErrors).toEqual([]);
  expect(runtime.pageErrors).toEqual([]);
  expect(runtime.externalRequests).toEqual([]);
}

export async function gotoWithTheme(page, path, theme) {
  await page.emulateMedia({ colorScheme: theme, reducedMotion: 'reduce' });
  const response = await page.goto(path, { waitUntil: 'load' });
  expect(response.status()).toBe(200);
  await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
  await page.waitForFunction(() =>
    Array.from(document.images).every((image) => image.complete),
  );
}

export async function expectNoBrokenImages(page) {
  const broken = await page
    .locator('img')
    .evaluateAll((images) =>
      images
        .filter((image) => !image.complete || image.naturalWidth === 0)
        .map((image) => image.currentSrc || image.src),
    );
  expect(broken).toEqual([]);
}

export async function expectNoHorizontalOverflow(page) {
  const report = await page.evaluate(() => {
    const root = document.documentElement;
    const offenders = Array.from(document.body.querySelectorAll('*'))
      .filter((element) => {
        const style = getComputedStyle(element);
        if (style.display === 'none' || style.visibility === 'hidden') {
          return false;
        }
        const bounds = element.getBoundingClientRect();
        return (
          bounds.width > 0 &&
          (bounds.left < -1 || bounds.right > root.clientWidth + 1)
        );
      })
      .slice(0, 12)
      .map((element) => ({
        selector: `${element.tagName.toLowerCase()}.${element.className}`,
        bounds: {
          left: element.getBoundingClientRect().left,
          right: element.getBoundingClientRect().right,
        },
      }));
    return {
      clientWidth: root.clientWidth,
      offenders,
      scrollWidth: root.scrollWidth,
    };
  });
  expect(
    report.scrollWidth,
    `horizontal overflow: ${JSON.stringify(report)}`,
  ).toBeLessThanOrEqual(report.clientWidth + 1);
}

export async function expectVisibleFocus(locator) {
  await expect(locator).toBeFocused();
  const focus = await locator.evaluate((element) => {
    const style = getComputedStyle(element);
    return {
      focusVisible: element.matches(':focus-visible'),
      outlineStyle: style.outlineStyle,
      outlineWidth: Number.parseFloat(style.outlineWidth),
    };
  });
  expect(focus.focusVisible).toBe(true);
  expect(focus.outlineStyle).not.toBe('none');
  expect(focus.outlineWidth).toBeGreaterThanOrEqual(2);
}

export async function captureScreenshot(page, testInfo, name) {
  await page.screenshot({
    animations: 'disabled',
    caret: 'hide',
    fullPage: false,
    path: testInfo.outputPath('screenshots', `${name}.png`),
  });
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
