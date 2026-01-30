import re

class JavaToPlaywrightConverter:
    def __init__(self):
        pass

    def convert(self, java_code: str) -> str:
        lines = java_code.split('\n')
        converted_lines = []
        
        # Header imports
        converted_lines.append("import { test, expect } from '@playwright/test';")
        converted_lines.append("")

        inside_test = False
        
        for line in lines:
            stripped = line.strip()
            indent = line[:len(line)-len(stripped)]
            
            # 1. Structural conversion
            if '@Test' in stripped:
                continue # Skip the annotation line, handle the method signature next
            
            # Match method signature: public void testName() {
            method_match = re.search(r'public\s+void\s+(\w+)\s*\(\)\s*\{', stripped)
            if method_match:
                test_name = method_match.group(1)
                converted_lines.append(f"{indent}test('{test_name}', async ({{ page }}) => {{")
                inside_test = True
                continue
            
            # Closing brace for test method
            if inside_test and stripped == '}':
                converted_lines.append(f"{indent}}});")
                inside_test = False
                continue
                
            # skip class definitions/imports for now to keep it simple
            if stripped.startswith('package ') or stripped.startswith('import ') or stripped.startswith('public class '):
                # converted_lines.append(f"// {stripped}") 
                continue

            # 2. Line-by-Line Logic conversion
            # Skip class closing brace if not in test
            if stripped == '}' and not inside_test:
                 continue

            new_line = self.convert_line(stripped)
            
            # If line wasn't empty and conversion happened, preserve indent
            if new_line:
                converted_lines.append(f"{indent}{new_line}")
                
        return "\n".join(converted_lines)

    def convert_line(self, line: str) -> str:
        if not line:
            return ""
        
        original = line
        
        # Variable Declaration: String x = "y"; -> const x = "y";
        # Very basic support
        line = re.sub(r'\bString\s+(\w+)\s*=', r'const \1 =', line)
        line = re.sub(r'\bint\s+(\w+)\s*=', r'const \1 =', line)
        line = re.sub(r'\bboolean\s+(\w+)\s*=', r'const \1 =', line)

        # Drivers
        # driver.get(...) -> await page.goto(...)
        line = re.sub(r'driver\.get\((.*)\)', r'await page.goto(\1)', line)
        
        # Locators: driver.findElement(By.id("..."))
        # Handle quotes carefully: By.id("val")
        line = re.sub(r'driver\.findElement\(By\.id\("(.*)"\)\)', r'page.locator("#\1")', line)
        # By.cssSelector("val")
        line = re.sub(r'driver\.findElement\(By\.cssSelector\("(.*)"\)\)', r'page.locator("\1")', line)
        # By.xpath("val")
        line = re.sub(r'driver\.findElement\(By\.xpath\("(.*)"\)\)', r'page.locator("xpath=\1")', line)
        
        # Actions
        # .sendKeys(...) -> .fill(...)
        line = re.sub(r'\.sendKeys\((.*)\)', r'.fill(\1)', line)
        # .click() -> .click() (Needs await)
        # Checks done later
        
        # Structuring
        # Assert.assertEquals(expected, actual) -> expect(actual).toBe(expected)
        # This is tricky because java is (expected, actual) usually, but Jest/PW is expect(actual).toBe(expected)
        # We'll assume simple args for now
        assert_match = re.search(r'Assert\.assertEquals\((.*),\s*(.*)\)', line)
        if assert_match:
            expected = assert_match.group(1)
            actual = assert_match.group(2)
            line = f"await expect({actual}).toBe({expected});"

        # Explicit waits
        line = re.sub(r'Thread\.sleep\((.*)\)', r'await page.waitForTimeout(\1)', line)
        
        # Get Title
        line = re.sub(r'driver\.getTitle\(\)', r'await page.title()', line)

        # Add await if missing and needed
        needs_await = ['page.goto', 'element.click', 'element.fill', 'page.locator', 'page.waitForTimeout', 'expect(']
        # Note: page.locator usually returns a locator, doesn't need await unless an action is chained.
        # But if it's `converted = page.locator(...)` -> `const converted = ...` no await.
        # If it is `page.locator(...).click()`, needs await.
        
        # Simple heuristic: if line starts with page. or element. and ends with );, add await
        # excluding imports/declarations
        if (line.startswith('page.') or '.click(' in line or '.fill(' in line) and not line.startswith('const') and not line.startswith('//') and 'await ' not in line:
            line = "await " + line

        return line

if __name__ == "__main__":
    converter = JavaToPlaywrightConverter()
    sample_java = """
    package com.example;
    import org.openqa.selenium.*;
    import org.testng.annotations.Test;
    
    public class LoginTest {
        @Test
        public void testLogin() {
            driver.get("https://example.com");
            driver.findElement(By.id("user")).sendKeys("admin");
            driver.findElement(By.id("pass")).sendKeys("1234");
            driver.findElement(By.id("loginBtn")).click();
            String title = driver.getTitle();
            Assert.assertEquals("Dashboard", title);
        }
    }
    """
    print(converter.convert(sample_java))
