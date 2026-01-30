# Findings & Research

## Discoveries

### Selenium to Playwright Mapping
| Selenium Java | Playwright JS/TS | Notes |
| :--- | :--- | :--- |
| `driver.get(url)` | `await page.goto(url)` | Async in PW |
| `driver.findElement(By.id("x"))` | `page.locator('#x')` | Locators are safer |
| `element.click()` | `await element.click()` | |
| `element.sendKeys("text")` | `await element.fill("text")` | .fill clears input first |
| `getText()` | `textContent()` / `innerText()` | |
| `Assert.assertEquals(a, b)` | `expect(a).toBe(b)` | Jest-like assertions |
| `Thread.sleep(1000)` | `await page.waitForTimeout(1000)` | Discouraged but direct map |
| `@Test` | `test('test name', async ({ page }) => { ... })` | Test runner change |
| `@BeforeClass` | `test.beforeAll(async () => { ... })` | |
| `@AfterClass` | `test.afterAll(async () => { ... })` | |

### Parsing Strategy
- **Regex Limitations**: Java allows multi-line statements and nested blocks. Simple regex replacement is insufficient for the whole file.
- **Hybrid Approach**: 
  1. Identify Class/Method structure using basic block parsing (counting `{` and `}`).
  2. Map TestNG methods to Playwright test blocks.
  3. Apply line-by-line regex replacements for common WebDriver commands inside the methods.
  4. "Readability" means generating clean `await` calls and converting variables to `const`/`let`.

## Constraints
- **TestNG Dependency**: The source code is assumed to use TestNG. JUnit might need different mappings (future scope).
- **Sync vs Async**: Java is blocking; Playwright is async. All interactions must be wrapped in `await`.
- **Stateless**: The converter doesn't know about external Page Objects unless the code is provided. We assume self-contained tests or best-effort conversion.
