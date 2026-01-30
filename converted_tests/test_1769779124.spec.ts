import { test, expect } from '@playwright/test';

test('testLogin', async () => {
  const page = await context.newPage();
  await page.goto('https://example.com');
  await page.locator('#user').fill('admin');
  await page.locator('#pass').fill('1234');
  await page.locator('#loginBtn').click();
  expect(page.title()).toBe('Dashboard');
});