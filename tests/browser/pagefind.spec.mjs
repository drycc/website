import { expect, test } from '@playwright/test';

async function searchUrls(page, queries) {
  return page.evaluate(async (terms) => {
    const pagefind = await import('/pagefind/pagefind.js');
    await pagefind.init();
    const output = {};
    for (const term of terms) {
      const result = await pagefind.search(term);
      const pages = await Promise.all(result.results.map((item) => item.data()));
      output[term] = pages.map((item) => item.url);
    }
    return output;
  }, queries);
}

test('English Pagefind results stay in the English locale', async ({ page }) => {
  await page.goto('/topics/quickstart-overview/', { waitUntil: 'networkidle' });
  const results = await searchUrls(page, [
    'Kubernetes',
    'drycc',
    'buildpacks',
    'controller api',
  ]);
  for (const [term, urls] of Object.entries(results)) {
    expect(urls.length, term).toBeGreaterThan(0);
    for (const url of urls) {
      expect(url, term).not.toContain('/zh-cn/');
      expect(url).not.toContain('-print/');
      expect(url).not.toContain('/search/');
      expect(url).not.toContain('404');
    }
  }
  expect(results.buildpacks).toContain('/topics/applications-using-buildpacks/');
  expect(results['controller api'].some((url) => url.includes('controller-api-v2-3'))).toBe(true);
});

test('Chinese Pagefind results stay in the Chinese locale and find mixed queries', async ({
  page,
}) => {
  await page.goto('/topics/zh-cn-quickstart-overview/', { waitUntil: 'networkidle' });
  const results = await searchUrls(page, [
    '容器',
    '健康检查',
    '安装 Workflow',
    '配置 Postgres',
    'SeaweedFS',
  ]);
  for (const [term, urls] of Object.entries(results)) {
    expect(urls.length, term).toBeGreaterThan(0);
    for (const url of urls) {
      expect(url === '/zh-cn/' || url.startsWith('/topics/zh-cn'), term).toBe(true);
      expect(url).not.toContain('-print/');
      expect(url).not.toContain('/search/');
    }
  }
  expect(results['容器']).toContain('/topics/zh-cn-applications-using-container-images/');
  expect(results['健康检查']).toContain('/topics/zh-cn-applications-managing-app-configuration/');
  expect(results['安装 Workflow']).toContain('/topics/zh-cn-quickstart-install-workflow/');
  expect(results['配置 Postgres']).toContain(
    '/topics/zh-cn-installing-workflow-configuring-postgres/',
  );
  expect(results.SeaweedFS).toContain('/topics/zh-cn-release-v1-8-1/');
  for (const url of results.SeaweedFS) {
    expect(url === '/zh-cn/' || url.startsWith('/topics/zh-cn')).toBe(true);
  }
});
