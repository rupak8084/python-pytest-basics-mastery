# Pytest Fundamentals: Assertions & Error Handling 🧪

This repository demonstrates the core concepts of the **Pytest** framework. It moves beyond simple scripts to automated test suites that verify logic, data integrity, and exception handling.

## 📂 Test Breakdown

### 1. Mathematical Logic (`test_multiplication`)
*   **Goal:** Verify basic arithmetic assertions.
*   **Logic:** Uses `==` and `!=` to validate calculation results.

### 2. String Validation (`test_string_search`)
*   **Goal:** Data Quality Check.
*   **Logic:** Uses membership operators (`in`, `not in`) to verify substrings and `len()` to check for empty strings.

### 3. List Integrity (`test_list_integrity`)
*   **Goal:** Array Verification.
*   **Logic:** Validates list length and index access (`users[0]`), simulating API response list checks.

### 4. JSON/Dictionary Structure (`test_dict_keys`)
*   **Goal:** API Schema Validation.
*   **Logic:** Verifies that specific keys (`id`, `role`) exist in a dictionary object, ensuring data completeness.

### 5. Negative Testing (`test_division_error`)
*   **Goal:** Exception Handling.
*   **Logic:** Uses `pytest.raises(ZeroDivisionError)` to assert that the code correctly handles invalid operations (e.g., dividing by zero).

## 🛠️ Tech Stack
*   **Language:** Python 3.x
*   **Framework:** `pytest`
*   **Command:** `pytest -v` (Verbose Mode)

---
*   [View My GitHub Profile](https://github.com/rupak8084)