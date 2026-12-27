# Lab 2: Writing Effective Test Cases

**Course:** 192-211 Automated Software Testing  
**University:** Siam University – International College  
**Student Name:** Lin Thant Maung  
**Student ID:** 6805140001

---

## 1. Overview

This lab focuses on writing effective and reliable automated tests using Python and pytest.

The main objectives are:
- Applying the Arrange-Act-Assert (AAA) pattern.
- Writing independent tests.
- Identifying boundary values and edge cases.
- Using descriptive test names.
- Performing positive and negative testing.

## 2. Project Structure

```text
quiz-02/
├── README.md
├── requirements.txt
├── bank.py
├── test_bank.py
├── test_bad_example.py
├── test_dependent.py
├── test_independent.py
├── grades.py
├── test_grades.py
├── test_named.py
├── validators.py
├── test_positive.py
└── test_negative.py
```

## 3. Exercises

### Exercise 1: Basic Bank Account Testing

Created a `BankAccount` class with deposit and withdrawal methods.

Tested whether depositing money correctly increases the account balance.

### Exercise 2: Test Independence

Demonstrated how shared state can make tests dependent on execution order.

- `test_dependent.py`: Uses a shared account object.
- `test_independent.py`: Creates a fresh account for each test.

The dependent withdrawal test fails when executed alone because the deposit test has not run first.

The independent withdrawal test passes when executed alone because it creates its own account.

### Exercise 3: Boundary Value Testing

Created a grade calculator that accepts scores from 0 to 100.

Tested:
- Minimum and maximum valid scores.
- Grade boundaries at 60, 70, and 80.
- Values immediately below the grade boundaries.
- Invalid scores below 0 and above 100.

### Exercise 4: Descriptive Test Names

Used meaningful test names to describe the behavior, condition, and expected result.

Example:

`test_withdraw_more_than_balance_raises_value_error`

### Exercise 5: Positive and Negative Testing

Created email and age validation functions.

**Positive testing:**
- Valid email addresses.
- Valid ages.
- Minimum and maximum allowed ages.

**Negative testing:**
- Invalid email addresses.
- Negative ages.
- Incorrect data types.

## 4. Installation

Activate the project's virtual environment from the repository root:

```bash
source .venv/bin/activate
```

Install the required package:

```bash
pip install -r quiz-02/requirements.txt
```

## 5. Running Tests

Run all Lab 2 tests:

```bash
python3 -m pytest quiz-02 -v
```

Run a specific test file:

```bash
python3 -m pytest quiz-02/test_grades.py -v
```

Run an individual test:

```bash
python3 -m pytest quiz-02/test_independent.py::test_withdraw_independent -v
```

## 6. Test Results

All 24 tests passed successfully.

```text
24 passed in 0.03s
```

The dependent test was also executed separately to demonstrate the shared-state problem. Its expected failure was observed when running the withdrawal test alone.

## 7. Review Questions and Answers

**Q1. Why must tests be independent of each other?**

Tests must be independent because each test should run separately without relying on another test's execution or results. This makes tests reliable, repeatable, and easier to debug.

**Q2. A function accepts scores from 0 to 100. What boundary values should you test?**

The important boundary values are:
- 0: Minimum valid score.
- -1: Just below the minimum.
- 100: Maximum valid score.
- 101: Just above the maximum.

For grade thresholds, values immediately below and at each threshold should also be tested, such as 59 and 60, 69 and 70, and 79 and 80.

**Q3. What is the difference between positive and negative testing?**

Positive testing checks whether a program correctly accepts valid inputs, while negative testing checks whether it correctly handles invalid inputs and raises the expected errors.

## 8. Learning Outcomes

Through this lab, I learned how to:
- Write focused and independent test cases.
- Avoid shared-state problems.
- Identify and test boundary values.
- Use descriptive test names.
- Test both valid and invalid inputs.
- Run automated tests using pytest.