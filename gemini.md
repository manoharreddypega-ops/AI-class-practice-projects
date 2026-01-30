# Project Constitution: Selenium Java to Playwright JS/TS Converter

## 1. Data Schemas

### Core Payload
- **Input Object**:
  ```json
  {
    "source_code": "String (Java Selenium/TestNG code)",
    "target_language": "String ('javascript' | 'typescript')",
    "options": {
      "include_comments": "Boolean"
    }
  }
  ```

- **Output Object**:
  ```json
  {
    "converted_code": "String (Playwright JS/TS code)",
    "status": "String ('success' | 'partial' | 'error')",
    "logs": [
      {
        "level": "info|warning|error",
        "message": "String"
      }
    ],
    "file_name_suggestion": "String (e.g., 'login.spec.ts')"
  }
  ```

## 2. Behavioral Rules

- **Readability First**: Do not perform strict line-by-line conversion if it results in unreadable code. Group actions logically where possible.
- **TestNG Support**: Recognize `@Test`, `@BeforeClass`, `@AfterClass` annotations and map them to Playwright's `test()`, `test.beforeAll()`, `test.afterAll()`.
- **UI & File Output**: The system must display the result in the UI *and* save it to a new directory.
- **Deterministic**: Use rule-based parsing (Regex/AST) for reliability. Avoid guessing.

## 3. Architectural Invariants

- **Frontend**: Simple Web App (Flask + HTML/CSS).
- **Backend**: Python Flask.
- **Engine**: **Local LLM (Ollama)** using `codellama`.
- **Fallback**: Regex-based parsing (optional, if LLM fails).
- **State**: Stateless conversion.

## 4. Maintenance Log
*(To be updated in Phase 5)*
