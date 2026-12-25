import { expect, test } from '@playwright/test';

import { gotoWithTheme } from './support.mjs';

async function computedDisplays(page, selectors) {
  return page.evaluate((requested) => {
    return Object.fromEntries(
      Object.entries(requested).map(([name, selector]) => {
        const element = document.querySelector(selector);
        if (!element) throw new Error(`missing print fixture: ${selector}`);
        return [name, getComputedStyle(element).display];
      }),
    );
  }, selectors);
}

test('print media omits breadcrumbs from a regular documentation page', async ({
  page,
}) => {
  await gotoWithTheme(page, '/docs/quickstart/install-cli-tools/', 'light');
  await expect(page.locator('[data-docs-breadcrumbs]')).toBeVisible();
  await page.emulateMedia({ media: 'print' });

  await expect
    .poll(() =>
      computedDisplays(page, {
        breadcrumbs: '[data-docs-breadcrumbs]',
      }),
    )
    .toEqual({ breadcrumbs: 'none' });
  await expect(page.locator('[data-docs-article]')).toBeVisible();
});

test('print media omits section navigation and its print action', async ({
  page,
}) => {
  await gotoWithTheme(page, '/docs/quickstart/', 'light');
  await expect(page.locator('[data-docs-breadcrumbs]')).toBeVisible();
  await expect(page.locator('.docs-section-cards')).toBeVisible();
  await expect(page.locator('.docs-print-link')).toBeVisible();
  await page.emulateMedia({ media: 'print' });

  await expect
    .poll(() =>
      computedDisplays(page, {
        breadcrumbs: '[data-docs-breadcrumbs]',
        sectionCards: '.docs-section-cards',
        printAction: '.docs-print-link',
      }),
    )
    .toEqual({
      breadcrumbs: 'none',
      sectionCards: 'none',
      printAction: 'none',
    });
  await expect(page.locator('[data-docs-article]')).toBeVisible();
});

test('dark-theme print media uses light-surface Chroma colors', async ({
  page,
}) => {
  await gotoWithTheme(page, '/docs/quickstart/install-cli-tools/', 'dark');
  await expect(page.locator('.chroma .s2')).not.toHaveCount(0);
  await expect(page.locator('.chroma .nb')).not.toHaveCount(0);
  await expect(page.locator('.chroma .err')).not.toHaveCount(0);
  await page.emulateMedia({ media: 'print' });

  await expect
    .poll(() =>
      page.evaluate(() => {
        const tokenColor = (selector) =>
          getComputedStyle(document.querySelector(selector)).color;
        return {
          background: getComputedStyle(document.querySelector('.chroma'))
            .backgroundColor,
          string: tokenColor('.chroma .s2'),
          builtin: tokenColor('.chroma .nb'),
          error: tokenColor('.chroma .err'),
        };
      }),
    )
    .toEqual({
      background: 'rgb(255, 255, 255)',
      string: 'rgb(10, 122, 68)',
      builtin: 'rgb(5, 80, 174)',
      error: 'rgb(165, 40, 52)',
    });
});
