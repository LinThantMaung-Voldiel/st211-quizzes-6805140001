# Lab 5 – Parameterized and Data-Driven Testing

**Course:** 192-211 Automated Software Testing  
**Student Name:** Lin Thant Maung  
**Student ID:** 6805140001  
**University:** Siam University

## Overview

This lab focuses on parameterized testing and data-driven testing using pytest.

It demonstrates how to execute tests with multiple input values, customize test IDs, parameterize fixtures, and load test data from external JSON and CSV files.

## Files

| File | Description |
|---|---|
| `mathutils.py` | Mathematical functions for testing |
| `test_param.py` | Basic parameterized tests |
| `test_factorial.py` | Parameterized factorial tests |
| `discount.py` | Discount calculation function |
| `test_discount.py` | Multiple discount test cases |
| `test_discount_errors.py` | Invalid discount input tests |
| `test_multi.py` | Multiple parameter combinations |
| `test_default_ids.py` | Default parameter IDs |
| `test_custom_ids.py` | Custom parameter IDs |
| `test_param_ids.py` | IDs using pytest.param() |
| `test_param_marks.py` | Individual parameter marks |
| `test_param_fixture.py` | Parameterized fixtures |
| `test_browsers.py` | Fixture setup and teardown |
| `test_cases.json` | External JSON test data |
| `test_data_driven.py` | JSON-driven tests |
| `logins.csv` | External CSV login test data |
| `validate.py` | Login validation function |
| `test_csv_driven.py` | CSV-driven tests |

## Topics Covered

- Basic parameterization with `@pytest.mark.parametrize`
- Multiple parameters and combinations
- Custom test IDs using `ids=`
- Individual test IDs using `pytest.param()`
- Applying marks to individual test cases
- Parameterized fixtures using `@pytest.fixture(params=...)`
- Fixture setup and teardown using `yield`
- Data-driven testing with JSON
- Data-driven testing with CSV

## Running Tests

Run all Lab 5 tests:

```bash
python3 -m pytest quiz-05 -v