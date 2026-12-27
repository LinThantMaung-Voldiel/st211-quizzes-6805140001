# Lab 4 - Fixtures and Test Data Management

**Student Name:** Lin Thant Maung  
**Student ID:** 6805140001  
**Course:** 192-211 Automated Software Testing  
**University:** Siam University

## Overview

This lab explores pytest fixtures and test data management.
It demonstrates how fixtures prepare reusable test data,
how setup and teardown work, and how test data can be shared
and parameterized.

## Project Structure

- `bank.py` - Bank account class used for testing.
- `conftest.py` - Shared pytest fixtures.
- `test_bank.py` - Tests for bank account operations and fixtures.
- `test_conftest.py` - Tests for shared fixtures and parameterization.
- `test_files.py` - Tests for file operations using tmp_path.
- `README.md` - Lab documentation.

## Concepts Covered

1. Function-scoped fixtures.
2. Module-scoped fixtures.
3. Setup and teardown using `yield`.
4. Shared fixtures using `conftest.py`.
5. Parameterized tests using `pytest.mark.parametrize`.
6. Temporary directories using `tmp_path`.
7. File creation, writing, and reading.

## How to Run

Run all Lab 4 tests:

```bash
python3 -m pytest quiz-04 -v