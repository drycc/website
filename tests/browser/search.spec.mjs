import { expect, test } from '@playwright/test';

import {
  expectOnlyLocale,
  resultPaths,
  searchWithKeyboard,
  trackExternalRequests,
} from './support.mjs';

const fixtures = [
  {
    name: 'English healthchecks',
    path: '/search/',
    query: 'healthchecks',
    expected: '/docs/applications/managing-app-configuration/',
    locale: 'en',
  },
  {
    name: 'English Controller API',
    path: '/search/',
    query: 'Controller API',
    expected: '/docs/reference-guide/controller-api-v2-3/',
    locale: 'en',
  },
  {
    name: 'Chinese 健康检查',
    path: '/zh-cn/search/',
    query: '健康检查',
    expected: '/zh-cn/docs/applications/managing-app-configuration/',
    locale: 'zh-cn',
  },
  {
    name: 'Chinese 应用配置',
    path: '/zh-cn/search/',
    query: '应用配置',
    expected: '/zh-cn/docs/applications/managing-app-configuration/',
    locale: 'zh-cn',
  },
  {
    name: 'mixed 安装 Workflow',
    path: '/zh-cn/search/',
    query: '安装 Workflow',
    expected: '/zh-cn/docs/installing-workflow/workflow/',
    locale: 'zh-cn',
  },
  {
    name: 'mixed 配置 Postgres',
    path: '/zh-cn/search/',
    query: '配置 Postgres',
    expected: '/zh-cn/docs/installing-workflow/configuring-postgres/',
    locale: 'zh-cn',
  },
  {
    name: 'Chinese legacy English-prose release',
    path: '/zh-cn/search/',
    query: 'New Drycc Workflow Release',
    expected: '/zh-cn/blog/2025/04/15/drycc-workflow-v1.8.1/',
    locale: 'zh-cn',
  },
];

for (const fixture of fixtures) {
  test(`search returns ${fixture.name} in its own locale`, async ({ page }) => {
    const externalRequests = trackExternalRequests(page);
    const results = await searchWithKeyboard(page, fixture.path, fixture.query);
    const paths = await resultPaths(results);

    expect(paths).toContain(fixture.expected);
    expectOnlyLocale(paths, fixture.locale);
    await expect(
      results.first().locator('[data-search-snippet]'),
    ).not.toBeEmpty();
    expect(externalRequests).toEqual([]);
  });
}

test('search exposes a loading state while the local engine loads', async ({
  page,
}) => {
  const externalRequests = trackExternalRequests(page);
  let releaseRequest;
  const requestGate = new Promise((resolve) => {
    releaseRequest = resolve;
  });
  await page.route('**/pagefind/pagefind.js', async (route) => {
    await requestGate;
    await route.continue();
  });

  await page.goto('/search/');
  const input = page.locator('[data-search-input]');
  await input.fill('healthchecks');
  await input.press('Enter');
  try {
    await expect(page.locator('[data-search-loading]')).toBeVisible();
  } finally {
    releaseRequest();
  }

  await expect(page.locator('[data-search-result]').first()).toBeVisible();
  await expect(page.locator('[data-search-loading]')).toBeHidden();
  expect(externalRequests).toEqual([]);
});

test('search reports a no-results state', async ({ page }) => {
  const externalRequests = trackExternalRequests(page);
  await page.goto('/search/');
  const input = page.locator('[data-search-input]');
  await input.fill('zxqjvnmw4815162342');
  await input.press('Enter');

  await expect(page.locator('[data-search-empty]')).toBeVisible();
  await expect(page.locator('[data-search-result]')).toHaveCount(0);
  await expect(page.locator('[data-search-loading]')).toBeHidden();
  expect(externalRequests).toEqual([]);
});

test.describe('search without JavaScript', () => {
  test.use({ javaScriptEnabled: false });

  test('search fallback links to the localized documentation', async ({
    page,
  }) => {
    const externalRequests = trackExternalRequests(page);
    await page.goto('/zh-cn/search/');
    const fallback = page.locator('[data-search-fallback]');
    await expect(fallback).toBeVisible();
    await expect(fallback).toHaveAttribute('href', '/zh-cn/docs/');
    expect(externalRequests).toEqual([]);
  });
});
