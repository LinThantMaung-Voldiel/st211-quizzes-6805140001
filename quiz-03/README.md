# Lab 3 – Assertions and Test Organization

**Course:** 192-211 Automated Software Testing  
**Student Name:** Lin Thant Maung  
**Student ID:** 6805140001  
**University:** Siam University

## Overview

This lab focuses on using different pytest assertions, organizing
tests into classes, applying markers, handling skipped and expected
failures, and configuring pytest.

## Files

- `test_floats.py` – Tests floating-point comparisons using pytest.approx().
- `test_collections.py` – Tests lists, dictionaries, and sets.
- `shopping.py` – Contains the ShoppingCart class.
- `test_shopping.py` – Tests ShoppingCart using a test class.
- `test_markers.py` – Demonstrates smoke, slow, and regression markers.
- `test_skipping.py` – Demonstrates skip, skipif, and xfail.
- `pytest.ini` – Configures pytest settings and custom markers.

## How to Run

Run all Lab 3 tests:

```bash
python3 -m pytest quiz-03