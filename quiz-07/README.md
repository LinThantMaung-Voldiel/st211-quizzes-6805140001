# Lab 7 – Code Coverage and Quality Metrics

**Course:** 192-211 Automated Software Testing  
**University:** Siam University – International College  
**Student Name:** Lin Thant Maung  
**Student ID:** 6805140001

## Overview

This lab explores code coverage and quality metrics using pytest and pytest-cov. It demonstrates how to measure executed code, identify missing lines, analyze branch coverage, and configure minimum coverage requirements.

## Files

| File | Description |
|---|---|
| `shipping.py` | Shipping calculation and free shipping functions |
| `test_shipping.py` | Initial shipping tests |
| `test_shipping_complete.py` | Complete shipping tests |
| `access.py` | User access-control function |
| `test_access_weak.py` | Demonstrates limited test combinations |
| `test_access_complete.py` | Tests all four access combinations |
| `utils.py` | Function demonstrating pragma exclusion |
| `test_utils.py` | Tests for utility function |
| `test_misleading.py` | Demonstrates misleading coverage |
| `.coveragerc` | Coverage configuration |

## Installation

Install pytest and pytest-cov:

```bash
python3 -m pip install pytest pytest-cov
```

## Running Tests and Coverage

Run shipping tests:

```bash
python3 -m pytest --cov=shipping --cov-report=term-missing test_shipping_complete.py
```

Generate HTML coverage report:

```bash
python3 -m pytest --cov=shipping --cov-report=html test_shipping_complete.py
```

Run branch coverage:

```bash
python3 -m pytest --cov=access --cov-branch --cov-report=term-missing test_access_complete.py
```

Run utility coverage:

```bash
python3 -m pytest --cov=utils --cov-report=term-missing test_utils.py
```

Open HTML report on macOS:

```bash
open htmlcov/index.html
```

## Coverage Configuration

The `.coveragerc` file configures:

- Branch coverage enabled by default.
- Source code measurement.
- Test and virtual environment exclusions.
- Minimum coverage threshold of 80%.
- Missing-line reporting.
- HTML report directory.

The `--cov-fail-under=80` option makes a coverage result below 80% fail, which is useful in continuous integration (CI).

## Concepts Learned

1. **Line Coverage:** Measures the percentage of executable statements run by tests.
2. **Branch Coverage:** Measures whether decision outcomes have been exercised.
3. **HTML Coverage:** Provides a visual report of covered and uncovered lines.
4. **Missing Lines:** Helps identify code that needs additional tests.
5. **Coverage Threshold:** Enforces a minimum coverage percentage.
6. **Pragma:** `# pragma: no cover` excludes selected lines from coverage measurement.
7. **Coverage Limitations:** High coverage does not guarantee correct or meaningful tests.

## Test Results

| Test File | Tests Passed | Coverage |
|---|---:|---:|
| `test_shipping_complete.py` | 5 | 100% |
| `test_access_complete.py` | 4 | 100% |
| `test_utils.py` | 3 | 100% |

The misleading test also demonstrated that a test can pass without verifying the expected result. Its coverage run measured 59%, below the configured 80% threshold.

## Review Questions

**1. What is the difference between line coverage and branch coverage?**

Line coverage measures whether executable statements run. Branch coverage checks whether decision outcomes, such as true and false paths, have been exercised.

**2. Why can a test achieve coverage while testing nothing?**

A test may execute code without checking its output or behavior. For example, `assert True` always passes regardless of whether the function returns the correct result.

**3. What does `--cov-fail-under` do, and why is it useful in CI?**

It sets a minimum required coverage percentage. If coverage falls below that threshold, the test command fails, helping prevent insufficient coverage from passing automated CI checks.

## Learning Outcomes

After completing this lab, I can:

- Measure code coverage using pytest-cov.
- Generate and interpret terminal and HTML coverage reports.
- Identify missing statements and branches.
- Write tests to improve coverage.
- Configure coverage requirements using `.coveragerc`.
- Understand why coverage percentage alone cannot guarantee software quality.