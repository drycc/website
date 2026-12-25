import { expect, test } from '@playwright/test';

import {
  expectNoHorizontalOverflow,
  expectRuntimeClean,
  expectVisibleFocus,
  gotoWithTheme,
  trackRuntime,
} from './support.mjs';

test('navigation skip link is the first visible keyboard target', async ({
  page,
}) => {
  await page.setViewportSize({ width: 360, height: 900 });
  await gotoWithTheme(page, '/', 'light');
  const skipLink = page.locator('.skip-link');

  await page.keyboard.press('Tab');
  await expectVisibleFocus(skipLink);
  await expect(skipLink).toHaveAttribute('href', '#main-content');
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(/#main-content$/);
  await expect(page.locator('#main-content')).toBeVisible();
});

for (const locale of [
  { id: 'en', path: '/', docs: '/docs/' },
  { id: 'zh-cn', path: '/zh-cn/', docs: '/zh-cn/docs/' },
]) {
  test(`navigation disclosures support ${locale.id} keyboard use at 360px`, async ({
    page,
  }) => {
    const runtime = await trackRuntime(page);
    await page.setViewportSize({ width: 360, height: 900 });
    await gotoWithTheme(page, locale.path, 'light');

    const menu = page.locator('.site-menu');
    const menuSummary = menu.locator('summary');
    await menuSummary.focus();
    await page.keyboard.press('Enter');
    await expect(menu).toHaveAttribute('open', '');
    await expectVisibleFocus(menuSummary);
    const docsLink = menu.locator('nav a').first();
    await expect(docsLink).toHaveAttribute('href', locale.docs);
    await page.keyboard.press('Tab');
    await expectVisibleFocus(docsLink);
    await expectNoHorizontalOverflow(page);

    await menuSummary.focus();
    await page.keyboard.press('Enter');
    await expect(menu).not.toHaveAttribute('open', '');

    const languages = page.locator('.site-languages');
    const languageSummary = languages.locator('summary');
    await languageSummary.focus();
    await page.keyboard.press('Space');
    await expect(languages).toHaveAttribute('open', '');
    await expectVisibleFocus(languageSummary);
    await expect(
      languages.locator(`a[hreflang="${locale.id}"][aria-current="page"]`),
    ).toBeVisible();
    await expectNoHorizontalOverflow(page);
    await languageSummary.focus();
    await page.keyboard.press('Space');
    await expect(languages).not.toHaveAttribute('open', '');

    expectRuntimeClean(runtime);
  });
}

for (const locale of [
  {
    id: 'en',
    path: '/docs/quickstart/install-cli-tools/',
    search: '/search/',
    label: 'Search Drycc',
  },
  {
    id: 'zh-cn',
    path: '/zh-cn/docs/quickstart/install-cli-tools/',
    search: '/zh-cn/search/',
    label: '搜索 Drycc',
  },
]) {
  test(`shared chrome reaches localized search from an ordinary ${locale.id} page`, async ({
    page,
  }) => {
    await gotoWithTheme(page, locale.path, 'light');
    const search = page.locator('.site-header [data-site-search]');
    await expect(search).toBeVisible();
    await expect(search).toHaveAccessibleName(locale.label);
    await search.click();

    await expect(page).toHaveURL(new RegExp(`${locale.search}$`));
    await expect(page.locator('[data-search-page]')).toBeVisible();
  });
}

for (const locale of [
  { id: 'en', path: '/docs/quickstart/install-cli-tools/' },
  {
    id: 'zh-cn',
    path: '/zh-cn/docs/quickstart/install-cli-tools/',
  },
]) {
  for (const width of [360, 768]) {
    test(`navigation mobile docs disclosures work for ${locale.id} at ${width}px`, async ({
      page,
    }) => {
      await page.setViewportSize({ width, height: 900 });
      await gotoWithTheme(page, locale.path, 'light');

      const mobileNavigation = page.locator('[data-docs-mobile-nav]');
      const navigationSummary = mobileNavigation.locator('summary').first();
      await navigationSummary.focus();
      await page.keyboard.press('Enter');
      await expect(mobileNavigation).toHaveAttribute('open', '');
      await expectVisibleFocus(navigationSummary);

      const current = mobileNavigation.locator('[aria-current="page"]');
      await expect(current).toBeVisible();
      const activeBranch = current.locator(
        'xpath=ancestor::details[@data-docs-nav-branch][1]',
      );
      await expect(activeBranch).toHaveAttribute('open', '');

      const mobileToc = page.locator('[data-docs-toc="mobile"]');
      const tocSummary = mobileToc.locator('summary');
      await tocSummary.focus();
      await page.keyboard.press('Space');
      await expect(mobileToc).toHaveAttribute('open', '');
      await expectVisibleFocus(tocSummary);
      await expect(
        mobileToc.locator('[data-docs-toc-tree] a').first(),
      ).toBeVisible();
      await expectNoHorizontalOverflow(page);
    });
  }
}

test('navigation desktop docs branch toggles without hiding the active page', async ({
  page,
}) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await gotoWithTheme(page, '/docs/quickstart/install-cli-tools/', 'light');
  const sidebar = page.locator('.docs-sidebar');
  await expect(sidebar).toBeVisible();
  await expect(page.locator('[data-docs-toc="desktop"]')).toBeVisible();

  const current = sidebar.locator('[aria-current="page"]');
  await expect(current).toBeVisible();
  const branch = sidebar.locator('[data-docs-nav-branch="docs/applications"]');
  expect(await branch.evaluate((element) => element.open)).toBe(false);
  const summary = branch.locator('summary').first();
  await summary.focus();
  await page.keyboard.press('Enter');
  expect(await branch.evaluate((element) => element.open)).toBe(true);
  await expectVisibleFocus(summary);
  await expect(branch.locator('[data-docs-nav-link]').first()).toBeVisible();
  await expect(current).toBeVisible();
});

test.describe('navigation without JavaScript', () => {
  test.use({ javaScriptEnabled: false });

  test('native disclosures and readable documentation remain available', async ({
    page,
  }) => {
    const runtime = await trackRuntime(page);
    await page.setViewportSize({ width: 360, height: 900 });
    await page.goto('/zh-cn/');
    const menu = page.locator('.site-menu');
    await menu.locator('summary').click();
    await expect(menu).toHaveAttribute('open', '');
    await menu.locator('a[href="/zh-cn/docs/"]').click();
    await expect(page).toHaveURL(/\/zh-cn\/docs\/$/);

    await page.goto('/docs/quickstart/install-cli-tools/');
    const mobileNavigation = page.locator('[data-docs-mobile-nav]');
    await mobileNavigation.locator('summary').first().click();
    await expect(mobileNavigation).toHaveAttribute('open', '');
    await expect(
      mobileNavigation.locator('[aria-current="page"]'),
    ).toBeVisible();
    await expect(page.locator('article h1')).toBeVisible();
    await expect(page.locator('article pre').first()).toBeVisible();
    await expect(page.locator('[data-code-copy]').first()).toBeHidden();
    await expectNoHorizontalOverflow(page);
    expectRuntimeClean(runtime);
  });

  for (const locale of [
    { id: 'en', path: '/search/', docs: '/docs/' },
    { id: 'zh-cn', path: '/zh-cn/search/', docs: '/zh-cn/docs/' },
  ]) {
    test(`${locale.id} fallback reaches documentation without JavaScript`, async ({
      page,
    }) => {
      await page.setViewportSize({ width: 360, height: 900 });
      await page.goto(locale.path);
      const fallback = page.locator('[data-search-fallback]');
      await expect(fallback).toBeVisible();
      await expect(fallback).toHaveAttribute('href', locale.docs);
      await fallback.click();
      await expect(page).toHaveURL(new RegExp(`${locale.docs}$`));
      await expect(page.locator('main h1')).toBeVisible();
    });
  }
});
