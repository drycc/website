import { expect, test } from '@playwright/test';

import { expectVisibleFocus } from './support.mjs';

for (const locale of [
  { id: 'en', path: '/', otherPath: '/docs/' },
  { id: 'zh-cn', path: '/zh-cn/', otherPath: '/zh-cn/docs/' },
]) {
  test(`theme follows the system and persists for ${locale.id}`, async ({
    page,
  }) => {
    await page.emulateMedia({ colorScheme: 'dark', reducedMotion: 'reduce' });
    await page.goto(locale.path);
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
    const toggle = page.locator('[data-theme-toggle]');
    await expect(toggle).toHaveAttribute('aria-pressed', 'true');

    await toggle.focus();
    await page.keyboard.press('Space');
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
    await expect(toggle).toHaveAttribute('aria-pressed', 'false');
    await expectVisibleFocus(toggle);
    expect(
      await page.evaluate(() => window.localStorage.getItem('drycc-theme')),
    ).toBe('light');

    await page.reload();
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
    await page.goto(locale.otherPath);
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');

    await page.emulateMedia({ colorScheme: 'dark', reducedMotion: 'reduce' });
    await page.reload();
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
    await toggle.focus();
    await page.keyboard.press('Enter');
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
    await expect(toggle).toHaveAttribute('aria-pressed', 'true');
    expect(
      await page.evaluate(() => window.localStorage.getItem('drycc-theme')),
    ).toBe('dark');
    await page.reload();
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  });
}
