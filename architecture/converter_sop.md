# SOP: Selenium Java to Playwright JS Conversion

## 1. Goal
Convert Java Selenium/TestNG code into functional Playwright JS/TS code using a rule-based approach.

## 2. Input/Output
- **Input:** String containing Java source code.
- **Output:** String containing Playwright source code.

## 3. Parsing Logic (Regex Streams)
The parser operates in passes:

### Pass 1: Structural Analysis
- Detect `package` (ignore)
- Detect `import` (ignore or map equivalents if crucial)
- Detect `public class X` -> `test.describe('X', ...)` (Optional, or just file-level scope)
- Detect `@Test public void testName()` -> `test('testName', async ({ page }) => { ... })`
- Detect `@Before...` / `@After...` -> `test.before...` / `test.after...`

### Pass 2: Line-by-Line Statement Mapping
For each line inside a test block:
1. **Navigations**: `driver.get(X)` -> `await page.goto(X)`
2. **Locators**: 
   - `By.id("x")` -> `page.locator('#x')`
   - `By.cssSelector("x")` -> `page.locator('x')`
   - `By.xpath("x")` -> `page.locator('xpath=x')`
3. **Actions**:
   - `.sendKeys(X)` -> `.fill(X)`
   - `.click()` -> `.click()`
   - `.getText()` -> `.textContent()`
4. **Assertions**:
   - `Assert.assertEquals(A, B)` -> `expect(A).toBe(B)`
   - `Assert.assertTrue(A)` -> `expect(A).toBeTruthy()`
5. **Waits**:
   - `Thread.sleep(X)` -> `await page.waitForTimeout(X)`

### Pass 3: Cleanup
- Wrap all async calls in `await`.
- Convert Java variable types (`String x = ...`) to `const x = ...` or `let x = ...`.
- Remove semi-colons (optional, but Playwright/JS style usually permits them).

## 4. Edge Cases
- **Commented Code**: Preserve // comments.
- **Complex Logic**: If `if/else` or loops exist, try to preserve structure but variable conversion might be brittle.
- **Unknown Commands**: Leave them as comments `// TODO: Manual conversion: <line>`
