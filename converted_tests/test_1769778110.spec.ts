import { expect, test } from '@playwright/test';

test('testLogin', async () => {
  const page = await context.newPage();
  await page.goto('https://example.com');
  const userLocator = page.locator('#user');
  await userLocator.fill('admin');
  const passLocator = page.locator('#pass');
  await passLocator.fill('1234');
  const loginBtnLocator = page.locator('#loginBtn');
  await loginBtnLocator.click();
  expect(page.title()).toBe('Dashboard');
});