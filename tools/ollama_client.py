import requests
import json
import logging

# Configure Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class OllamaConverter:
    def __init__(self, model="codellama", url="http://localhost:11434/api/generate"):
        self.model = model
        self.url = url

    def convert(self, java_code: str) -> str:
        """
        Sends the Java code to Ollama (codellama) and asks for Playwright JS/TS conversion.
        """
        if not java_code or not java_code.strip():
            return ""

        prompt = self._construct_prompt(java_code)
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2  # Low temperature for deterministic code
            }
        }

        try:
            logging.info(f"Sending request to Ollama ({self.model})...")
            response = requests.post(self.url, json=payload)
            response.raise_for_status()
            
            result = response.json()
            generated_text = result.get("response", "")
            
            # Post-process: Extract code block if wrapped in markdown
            return self._extract_code(generated_text)

        except Exception as e:
            logging.error(f"Ollama conversion failed: {e}")
            return f"// Error: Conversion failed due to {str(e)}\n\n// Original Code:\n{java_code}"

    def _construct_prompt(self, java_code: str) -> str:
        return f"""
You are an expert Test Automation Engineer. Convert the following Selenium Java code into Playwright TypeScript.

**Input Code (Java):**
```java
{java_code}
```

**Rules:**
1. Use `@playwright/test` syntax (`test`, `expect`, `test.beforeAll`, etc).
2. Convert `driver.get` to `await page.goto`.
3. Convert `findElement` to `page.locator`.
4. Convert `sendKeys` to `.fill`.
5. Ensure all async operations have `await`.
6. Output ONLY the converted TypeScript code. Do not add explanations.
7. Wrap the code in a `test` block if it's a test method.

**Refactoring:**
- Prioritize readability.
- Use `const` for variables.

**Output (TypeScript):**
"""

    def _extract_code(self, text: str) -> str:
        """
        Extracts code from markdown code blocks if present.
        """
        if "```" in text:
            # Simple extraction of content between ```typescript or ```javascript or just ```
            import re
            match = re.search(r'```(?:typescript|javascript|ts|js)?\n(.*?)```', text, re.DOTALL)
            if match:
                return match.group(1).strip()
        
        return text.strip()

if __name__ == "__main__":
    converter = OllamaConverter()
    sample = """
    driver.get("http://google.com");
    driver.findElement(By.name("q")).sendKeys("Playwright");
    """
    print(converter.convert(sample))
