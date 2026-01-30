import { test, expect } from '@playwright/test';

let page: Page;

beforeAll(async () => {
  const browser = await chromium.launch();
  page = await browser.newPage();
});

afterAll(async () => {
  await page.close();
});

test('search product', async () => {
  // Navigate to Flipkart
  await page.goto('https://www.flipkart.com');

  // Close login popup if it appears
  try {
    const closeBtn = await page.$x("//button[contains(text(),'✕')]");
    await closeBtn.click();
  } catch (e) {
    console.log('Login popup not displayed.');
  }

  // Enter search term
  const searchBox = await page.locator('name=q');
  await searchBox.fill('laptop');
  await searchBox.submit();

  // Wait for results to load
  await page.waitForSelector('div._4rR01T', { state: 'visible' });

  // Fetch product titles
  const products = await page.$$eval('div._4rR01T', (elements) => elements.map((element) => element.textContent));
  console.log(`Found ${products.length} products:`);
  for (const product of products) {
    console.log(product);
  }
});