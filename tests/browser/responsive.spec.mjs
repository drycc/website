import { expect, test } from '@playwright/test';

import {
  PAGE_FIXTURES,
  THEMES,
  VIEWPORT_WIDTHS,
  captureScreenshot,
  expectNoBrokenImages,
  expectNoHorizontalOverflow,
  expectRuntimeClean,
  gotoWithTheme,
  trackRuntime,
} from './support.mjs';

for (const fixture of PAGE_FIXTURES) {
  for (const width of VIEWPORT_WIDTHS) {
    test(`responsive ${fixture.id} at ${width}px in both themes`, async ({
      page,
    }, testInfo) => {
      const runtime = await trackRuntime(page);
      await page.setViewportSize({ width, height: 900 });

      for (const theme of THEMES) {
        await gotoWithTheme(page, fixture.path, theme);
        if (fixture.images) {
          await expect(page.locator('main img').first()).toBeVisible();
        }
        await expectNoBrokenImages(page);
        await expectNoHorizontalOverflow(page);

        if (fixture.kind === 'docs') {
          const mobileNavigation = page.locator('[data-docs-mobile-nav]');
          const desktopNavigation = page.locator('.docs-sidebar');
          if (width < 1024) {
            await expect(mobileNavigation).toBeVisible();
            await expect(desktopNavigation).toBeHidden();
          } else {
            await expect(mobileNavigation).toBeHidden();
            await expect(desktopNavigation).toBeVisible();
          }

          const mobileToc = page.locator('[data-docs-toc="mobile"]');
          const desktopToc = page.locator('[data-docs-toc="desktop"]');
          if (width < 1440) {
            await expect(mobileToc).toBeVisible();
            await expect(desktopToc).toBeHidden();
          } else {
            await expect(mobileToc).toBeHidden();
            await expect(desktopToc).toBeVisible();
          }
        }

        await captureScreenshot(
          page,
          testInfo,
          `${fixture.id}-${width}-${theme}`,
        );

        if (fixture.chroma) {
          await expect(page.locator('pre.chroma').first()).toBeVisible();
          await expect(
            page.locator('pre.chroma span[class]').first(),
          ).toBeVisible();
          await page
            .locator('pre.chroma')
            .first()
            .screenshot({
              animations: 'disabled',
              path: testInfo.outputPath(
                'screenshots',
                `${fixture.id}-${width}-${theme}-chroma.png`,
              ),
            });
        }
      }

      expectRuntimeClean(runtime);
    });
  }
}
