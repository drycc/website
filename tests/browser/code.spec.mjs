import { expect, test } from '@playwright/test';

import { expectVisibleFocus, gotoWithTheme } from './support.mjs';

for (const locale of [
  {
    id: 'en',
    path: '/docs/applications/managing-app-configuration/',
    copied: 'Copied to clipboard',
  },
  {
    id: 'zh-cn',
    path: '/zh-cn/docs/applications/managing-app-configuration/',
    copied: '已复制到剪贴板',
  },
]) {
  test(`code copying preserves ${locale.id} code text exactly`, async ({
    page,
    context,
  }) => {
    await context.grantPermissions(['clipboard-read', 'clipboard-write']);
    await gotoWithTheme(page, locale.path, 'light');
    const container = page.locator('[data-code-copy-container]').first();
    const code = container.locator('pre > code');
    const expected = await code.textContent();
    expect(expected.trim().length).toBeGreaterThan(0);

    const button = container.locator('[data-code-copy]');
    await expect(button).toBeVisible();
    await button.focus();
    await page.keyboard.press('Enter');
    await expectVisibleFocus(button);
    await expect(button).toHaveAttribute('data-copy-state', 'copied');
    await expect(container.locator('[data-code-copy-status]')).toHaveText(
      locale.copied,
    );
    expect(await page.evaluate(() => navigator.clipboard.readText())).toBe(
      expected,
    );
  });
}

for (const locale of [
  { id: 'en', path: '/' },
  { id: 'zh-cn', path: '/zh-cn/' },
]) {
  test(`code homepage copy excludes prompts for ${locale.id}`, async ({
    page,
    context,
  }) => {
    await context.grantPermissions(['clipboard-read', 'clipboard-write']);
    await gotoWithTheme(page, locale.path, 'light');
    const commands = await page
      .locator('[data-home-command]')
      .evaluateAll((elements) =>
        elements.map((element) => element.textContent),
      );
    const expected = commands.join('\n');
    expect(commands[0]).toBe('git clone https://github.com/drycc/samples.git');
    expect(commands).toContain('git push drycc main');

    const button = page.locator('[data-home-copy]');
    await expect(button).toBeVisible();
    await button.focus();
    await page.keyboard.press('Space');
    await expect(page.locator('[data-home-copy-status]')).not.toBeEmpty();
    expect(await page.evaluate(() => navigator.clipboard.readText())).toBe(
      expected,
    );
    for (const line of expected.split('\n')) {
      expect(line.startsWith('$')).toBe(false);
    }
  });
}

test('code Chroma tokens change with the reading theme', async ({ page }) => {
  await gotoWithTheme(page, '/docs/quickstart/install-cli-tools/', 'light');
  const token = page.locator('pre.chroma .s2').first();
  await expect(token).toBeVisible();
  const lightColor = await token.evaluate(
    (element) => getComputedStyle(element).color,
  );
  const lightBackground = await token
    .locator('xpath=ancestor::pre[1]')
    .evaluate((element) => getComputedStyle(element).backgroundColor);

  await page.locator('[data-theme-toggle]').click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  const darkColor = await token.evaluate(
    (element) => getComputedStyle(element).color,
  );
  const darkBackground = await token
    .locator('xpath=ancestor::pre[1]')
    .evaluate((element) => getComputedStyle(element).backgroundColor);
  expect(darkColor).not.toBe(lightColor);
  expect(darkBackground).not.toBe(lightBackground);
});
