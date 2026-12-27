# Lab 1: Testing Fundamentals and Your First Automated Test

**Course:** 192-211 Automated Software Testing  
**University:** Siam University – International College  
**Student Name:** Lin Thant Maung  
**Student ID:** 6805140001

## 1. Overview

This lab introduces the fundamentals of automated software testing using Python and pytest.

The objectives are to understand how pytest discovers and executes tests, write basic test functions, apply the Arrange-Act-Assert (AAA) pattern, identify and fix failing tests, and test functions that raise exceptions.

## 2. Project Files

| File | Description |
|---|---|
| `calculator.py` | Contains addition, subtraction, multiplication, and division functions. |
| `test_calculator.py` | Tests the calculator functions and demonstrates the AAA pattern. |
| `test_first.py` | Contains basic tests for addition, string operations, and list length. |
| `test_output.py` | Demonstrates displaying output while running pytest. |
| `test_failing.py` | Demonstrates a corrected test after an intentional assertion failure. |
| `test_exceptions.py` | Tests exception handling using `pytest.raises()`. |
| `requirements.txt` | Lists the required Python package, pytest. |

## 3. Installation

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required package:

```bash
python3 -m pip install -r quiz-01/requirements.txt
```

## 4. Running the Tests

Run all Lab 1 tests:

```bash
python3 -m pytest quiz-01 -v
```

To display printed output during testing:

```bash
python3 -m pytest quiz-01/test_output.py -v -s
```

## 5. Test Results

**Result: 12 tests passed**

| Test File | Passed |
|---|---:|
| `test_calculator.py` | 5 |
| `test_exceptions.py` | 2 |
| `test_failing.py` | 1 |
| `test_first.py` | 3 |
| `test_output.py` | 1 |
| **Total** | **12** |

All 12 tests passed successfully.

The output test also displayed:

```text
The value is 42
```

## 6. Review Questions and Answers

**Q1. What naming rule must a test function follow for pytest to find it?**

A: A test function name must begin with `test_`. Test files should normally begin with `test_` or end with `_test.py` so pytest can discover them.

**Q2. What does the AAA pattern stand for?**

A: AAA stands for:

- **Arrange:** Prepare the data and conditions required for the test.
- **Act:** Execute the function or action being tested.
- **Assert:** Check whether the actual result matches the expected result.

**Q3. How do you test that a function correctly raises an exception?**

A: Use `pytest.raises()` to check whether the expected exception is raised.

Example:

```python
import pytest

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

## 7. Learning Summary

Through this lab, I learned how to:

- Set up a Python virtual environment and install pytest.
- Write and execute automated test functions.
- Understand pytest test discovery and naming conventions.
- Use Python's `assert` statement to verify expected results.
- Apply the Arrange-Act-Assert (AAA) testing pattern.
- Identify and correct failing tests.
- Test exceptions using `pytest.raises()`.
- Run tests and interpret pytest results.

**Conclusion:** This lab helped me understand the fundamentals of automated software testing and how to use pytest to verify that Python functions work as expected.