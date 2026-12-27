# Lab 6 — Mocking and Test Doubles

**Course:** 192-211 Automated Software Testing  
**University:** Siam University — International College  
**Student Name:** Lin Thant Maung  
**Student ID:** 6805140001

## 1. Overview

This lab focuses on mocking and test doubles using Python's built-in `unittest.mock` library and pytest.

The purpose of mocking is to replace real dependencies with controlled objects during testing. This allows tests to run independently of external services, random values, network connections, and changing system time.

## 2. Files and Descriptions

| File | Description |
|---|---|
| `weather.py` | Demonstrates random weather conditions. |
| `test_problem.py` | Tests a function with random output. |
| `test_mock_basics.py` | Demonstrates Mock objects, return values, and spec. |
| `payment.py` | Implements payment gateway and order processing. |
| `test_payment.py` | Tests successful and invalid payment processing. |
| `weather_service.py` | Provides temperature and weather report functions. |
| `test_patch_context.py` | Demonstrates patching with a context manager. |
| `test_patch_decorator.py` | Demonstrates patching with a decorator. |
| `test_patch_method.py` | Demonstrates `patch.object()`. |
| `test_verify_calls.py` | Verifies mock calls and arguments. |
| `test_mock_exceptions.py` | Tests exceptions using `side_effect`. |
| `retry.py` | Implements payment retry logic. |
| `test_retry.py` | Tests successful retries and repeated failures. |
| `test_mock_time.py` | Demonstrates mocking system time. |
| `test_side_effect_func.py` | Demonstrates dynamic behavior using `side_effect`. |

## 3. Concepts Learned

### Mock Objects
- Creating mock objects with `Mock()`.
- Controlling results using `return_value`.
- Restricting mock attributes using `spec`.

### Dependency Injection
- Passing dependencies into a class through its constructor.
- Replacing real services with mock objects during testing.

### Patching
- Using `patch()` as a context manager.
- Using `@patch()` as a decorator.
- Using `patch.object()` to replace object attributes.
- Understanding that patches temporarily replace dependencies and restore them afterward.

### Verifying Mock Calls
- `assert_called()`
- `assert_called_once()`
- `assert_called_with()`
- `assert_called_once_with()`
- `assert_any_call()`
- `assert_not_called()`
- `call_count`
- `call_args_list`

### Side Effects
- Simulating exceptions.
- Returning a sequence of results.
- Testing retry mechanisms.
- Using callable functions as side effects.

### Mocking Time
- Using `patch()` to control system time.
- Making time-dependent tests predictable.

## 4. Running the Tests

Run all Lab 6 tests from the repository root:

```bash
python3 -m pytest quiz-06 -v
```

Run an individual test file:

```bash
python3 -m pytest quiz-06/test_payment.py -v
```

## 5. Test Results

**Final Test Results:**
- Total tests: 14
- Passed: 14
- Failed: 0

All 14 tests passed successfully.

## 6. Review Questions and Answers

**Q1. Why should we mock a payment gateway in tests? Give two reasons.**

1. To avoid making real financial transactions during testing.
2. To make tests predictable and independent of external payment services or network availability.

**Q2. What is the difference between `return_value` and `side_effect`?**

`return_value` specifies a fixed value returned by a mock. `side_effect` can raise exceptions, return a sequence of values, or execute a function.

**Q3. If a module imports requests and calls `requests.get()`, what should we patch?**

We should patch `requests.get` where it is used in the module. For example, `patch("app.requests.get")`.

**Q4. Why can a mistyped assertion method make a test pass, and how can we prevent it?**

Mock objects can automatically create attributes that do not exist on the real object. A misspelled method may therefore fail to detect the intended behavior. We can prevent this by using `Mock(spec=RealClass)` or `autospec=True`.

**Q5. Name one thing that should not be mocked and explain why.**

Pure functions or the actual code under test should generally not be mocked because we want to verify their real behavior rather than replace it with artificial behavior.

## 7. Learning Outcomes

After completing this lab, I can:

- Create and configure mock objects.
- Replace dependencies using patching.
- Verify function calls and arguments.
- Simulate exceptions and external service failures.
- Test retry mechanisms.
- Control time-dependent behavior.
- Write more predictable and independent automated tests.