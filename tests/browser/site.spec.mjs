import { expect, test } from '@playwright/test';

const ORIGIN = 'http://127.0.0.1:1313';

function watchRuntime(page) {
  const external = [];
  const errors = [];
  page.on('request', (request) => {
    const url = new URL(request.url());
    if (['http:', 'https:'].includes(url.protocol) && url.origin !== ORIGIN) {
      external.push(request.url());
    }
  });
  page.on('pageerror', (error) => errors.push(String(error)));
  page.on('console', (message) => {
    if (message.type() === 'error') errors.push(message.text());
  });
  return { external, errors };
}

test('homepage presents the Drycc quickstart and brand on desktop', async ({ page }) => {
  const runtime = watchRuntime(page);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/', { waitUntil: 'networkidle' });
  await expect(page).toHaveTitle(/Drycc/);
  const logo = page.locator('.site-header .site-brand-mark');
  await expect(logo).toBeVisible();
  expect(await logo.getAttribute('src')).toBe('/img/drycc-mark.svg');
  expect(await logo.evaluate((img) => img.naturalWidth)).toBeGreaterThan(0);
  const terminal = page.locator('.home-quickstart-code');
  await expect(terminal).toContainText('git clone https://github.com/drycc/samples.git');
  await expect(terminal).toContainText(
    'drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue',
  );
  await expect(page.locator('.home-hero')).toContainText('drycc create does not install Workflow');
  await expect(page.locator('.home-hero a', { hasText: 'Quickstart' })).toHaveAttribute(
    'href',
    '/topics/quickstart-overview/',
  );
  await expect(page.locator('.home-section-docs')).toContainText('Controller API');
  expect(runtime.external).toEqual([]);
  expect(runtime.errors).toEqual([]);
});

test('homepage navigation and layout work on mobile', async ({ page }) => {
  const runtime = watchRuntime(page);
  await page.setViewportSize({ width: 375, height: 812 });
  await page.goto('/', { waitUntil: 'networkidle' });
  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth - window.innerWidth,
  );
  expect(overflow).toBeLessThanOrEqual(1);
  const toggle = page.locator('.site-nav-toggle');
  await expect(toggle).toBeVisible();
  await toggle.click();
  await expect(page.locator('#site-nav')).toHaveClass(/is-open/);
  await expect(toggle).toHaveAttribute('aria-expanded', 'true');
  await expect(page.locator('.site-header .site-brand-mark')).toBeVisible();
  expect(runtime.external).toEqual([]);
  expect(runtime.errors).toEqual([]);
});

test('documentation provides navigation and code copying', async ({ page, context }) => {
  const runtime = watchRuntime(page);
  await context.grantPermissions(['clipboard-read', 'clipboard-write']);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/topics/users-cli/', { waitUntil: 'networkidle' });
  await expect(page.locator('h1.docs-page-title')).toHaveText('Drycc Workflow CLI');
  await expect(page.locator('.docs-sidebar')).toBeVisible();
  await expect(page.locator('.docs-menu-current')).toHaveAttribute('aria-current', 'page');
  await expect(page.locator('.docs-menu-current')).toHaveAttribute('href', '/topics/users-cli/');
  await expect(page.locator('.docs-menu details[open]')).toContainText(
    'Drycc Workflow CLI',
  );
  await expect(page.locator('.docs-breadcrumbs')).toContainText('Documentation');
  await expect(page.locator('.docs-pager')).toBeVisible();
  const code = page
    .locator('.docs-prose pre code', { hasText: 'go-template=' })
    .first();
  await expect(code).toContainText('{{index .data "tls.crt" | base64decode}}');
  const copyButton = page.locator('.code-copy-button').first();
  await expect(copyButton).toBeVisible();
  await copyButton.click();
  await expect(copyButton).toHaveClass(/copied/);
  await expect(copyButton.locator('.code-copy-label')).toHaveText('Copied');
  expect(runtime.external).toEqual([]);
  expect(runtime.errors).toEqual([]);
});

test('language switching links to the translated topic and keeps Chinese anchors', async ({
  page,
}) => {
  const runtime = watchRuntime(page);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/topics/users-cli/#tls-certificate-verification', {
    waitUntil: 'networkidle',
  });
  expect(await page.locator('#tls-certificate-verification').count()).toBe(1);
  await page.locator('.lang-switch summary').click();
  const link = page.locator('.lang-switch-menu a');
  await expect(link).toHaveAttribute('href', '/topics/zh-cn-users-cli/');
  await link.click();
  await page.waitForLoadState('networkidle');
  expect(await page.locator('html').getAttribute('lang')).toBe('zh-CN');
  await expect(page.locator('h1.docs-page-title')).toHaveText('Drycc Workflow 命令行界面');
  expect(await page.locator('#tls-certificate-verification').count()).toBe(1);
  await expect(page.locator('.code-copy-button').first()).toBeVisible();
  expect(runtime.external).toEqual([]);
  expect(runtime.errors).toEqual([]);
});

test('Chinese documentation is usable on mobile', async ({ page }) => {
  const runtime = watchRuntime(page);
  await page.setViewportSize({ width: 375, height: 812 });
  await page.goto('/topics/zh-cn-quickstart-install-workflow/', {
    waitUntil: 'networkidle',
  });
  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth - window.innerWidth,
  );
  expect(overflow).toBeLessThanOrEqual(1);
  const sidebar = page.locator('details.docs-sidebar');
  await expect(sidebar).not.toHaveAttribute('open', '');
  await sidebar.locator('> summary').click();
  await expect(sidebar).toHaveAttribute('open', '');
  await expect(sidebar).toContainText('快速开始');
  await expect(page.locator('.code-copy-button').first()).toBeVisible();
  expect(runtime.external).toEqual([]);
  expect(runtime.errors).toEqual([]);
});

test('about, community, search, and 404 pages render with the shared site shell', async ({
  page,
}) => {
  const runtime = watchRuntime(page);
  for (const [path, marker] of [
    ['/topics/about/', 'Mission'],
    ['/topics/zh-cn-about/', '使命'],
    ['/topics/community/', 'Connect with the community'],
    ['/topics/zh-cn-community/', '与社区交流'],
    ['/search/', 'Search'],
    ['/404.html', 'File Not Found'],
  ]) {
    await page.goto(path, { waitUntil: 'networkidle' });
    await expect(page.locator('body')).toContainText(marker);
    await expect(page.locator('.site-header .site-brand-name')).toHaveText('Drycc');
  }
  await page.goto('/topics/quickstart-overview/', { waitUntil: 'networkidle' });
  await expect(page.locator('#site-search pagefind-modal-trigger')).toBeVisible();
  expect(runtime.external).toEqual([]);
  expect(runtime.errors).toEqual([]);
});
test('Chinese homepage renders localized content and switches to English', async ({ page }) => {
  const runtime = watchRuntime(page);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/zh-cn/', { waitUntil: 'networkidle' });
  expect(await page.locator('html').getAttribute('lang')).toBe('zh-CN');
  await expect(page.locator('h1')).toHaveText('Drycc');
  await expect(page.locator('.home-hero')).toContainText('在 Kubernetes 上构建、部署并扩展应用。');
  await expect(page.locator('.home-quickstart')).toContainText('drycc create proper-barbecue');
  await expect(page.locator('.home-hero a', { hasText: '快速开始' })).toHaveAttribute(
    'href',
    '/topics/zh-cn-quickstart-overview/',
  );
  await expect(page.locator('.home-section-docs')).toContainText('Controller API');
  await expect(page.locator('.site-header .site-brand')).toHaveAttribute('href', '/zh-cn/');
  await page.locator('.lang-switch summary').click();
  const switchLink = page.locator('.lang-switch-menu a');
  await expect(switchLink).toHaveAttribute('href', '/');
  await switchLink.click();
  await page.waitForLoadState('networkidle');
  expect(await page.locator('html').getAttribute('lang')).toBe('en');
  await expect(page.locator('.home-hero')).toContainText('Build, deploy, and scale applications on Kubernetes.');
  expect(runtime.external).toEqual([]);
  expect(runtime.errors).toEqual([]);
});
