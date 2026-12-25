import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';

import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

import { PAGE_FIXTURES, THEMES, gotoWithTheme } from './support.mjs';

const WCAG_AA_TAGS = [
  'wcag2a',
  'wcag2aa',
  'wcag21a',
  'wcag21aa',
  'wcag22a',
  'wcag22aa',
];

function reviewData(results) {
  const summarizeNodes = (nodes) =>
    nodes.map((node) => ({
      failureSummary: node.failureSummary,
      html: node.html,
      target: node.target,
    }));
  return {
    incomplete: results.incomplete.map((result) => ({
      description: result.description,
      id: result.id,
      impact: result.impact,
      nodes: summarizeNodes(result.nodes),
    })),
    violations: results.violations.map((result) => ({
      description: result.description,
      help: result.help,
      helpUrl: result.helpUrl,
      id: result.id,
      impact: result.impact,
      nodes: summarizeNodes(result.nodes),
    })),
  };
}

async function expectWcagAa(page, testInfo, label) {
  const results = await new AxeBuilder({ page })
    .withTags(WCAG_AA_TAGS)
    .analyze();
  const review = reviewData(results);
  const artifactPath = testInfo.outputPath('axe', `${label}-axe-review.json`);
  await mkdir(path.dirname(artifactPath), { recursive: true });
  await writeFile(artifactPath, JSON.stringify(review, null, 2));
  await testInfo.attach(`${label}-axe-review.json`, {
    contentType: 'application/json',
    path: artifactPath,
  });
  expect(
    review.violations,
    `${label} WCAG AA violations:\n${JSON.stringify(review.violations, null, 2)}`,
  ).toEqual([]);
}

for (const fixture of PAGE_FIXTURES) {
  test(`accessibility WCAG AA ${fixture.id} in light and dark`, async ({
    page,
  }, testInfo) => {
    test.setTimeout(120_000);
    await page.setViewportSize({ width: 1440, height: 900 });
    for (const theme of THEMES) {
      await gotoWithTheme(page, fixture.path, theme);
      if (fixture.chroma) {
        await expect(
          page.locator('pre.chroma span[class]').first(),
        ).toBeVisible();
      }
      await expectWcagAa(page, testInfo, `${fixture.id}-${theme}`);
    }
  });
}

for (const locale of [
  { id: 'en', path: '/docs/quickstart/install-cli-tools/' },
  {
    id: 'zh-cn',
    path: '/zh-cn/docs/quickstart/install-cli-tools/',
  },
]) {
  test(`accessibility WCAG AA ${locale.id} mobile disclosures in both themes`, async ({
    page,
  }, testInfo) => {
    test.setTimeout(120_000);
    await page.setViewportSize({ width: 360, height: 900 });
    for (const theme of THEMES) {
      await gotoWithTheme(page, locale.path, theme);
      const menuSummary = page.locator('.site-menu > summary');
      await menuSummary.click();
      await expectWcagAa(page, testInfo, `${locale.id}-mobile-header-${theme}`);
      await menuSummary.click();
      await page.locator('[data-docs-mobile-nav] > summary').click();
      await page.locator('[data-docs-toc="mobile"] > summary').click();
      await expectWcagAa(page, testInfo, `${locale.id}-mobile-docs-${theme}`);
    }
  });
}
