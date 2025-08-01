# TDD String Calculator

This project implements a **String Calculator** using **Test-Driven Development (TDD)** in Python.

Each new feature is introduced through a failing test case, followed by the implementation, and finished with a passing test — following the Red-Green-Refactor cycle.

## Features Implemented

- ✅ Return 0 for an empty string
- ✅ Return a number when only one number is passed
- ✅ Return the sum when two numbers are passed
- ✅ Handle an unknown number of comma-separated numbers
- ✅ Support newlines (`\n`) as delimiters
- ✅ Support custom delimiters using `//[delimiter]\n`
- ✅ Raise exception on negative numbers with the list of them
- ✅ Ignore numbers > 1000
- ✅ Support delimiters of any length `[***]`
- ✅ Support multiple custom delimiters `[delim1][delim2]`
- ✅ Many edge cases and input validation

## How to Run

Make sure you have 

Make sure you have Python installed.

```bash
python -m unittest test_string_calculator.py
```
## Commit Style

This project follows a simplified form of **Conventional Commits**, using only:

| Type     | Purpose                            |
|----------|------------------------------------|
| `feat:`  | New feature implementation         |
| `test:`  | New or updated test cases          |

**Example commits**:
```bash
git commit -m "feat: support custom delimiters"
git commit -m "test: add test for multiple delimiters"
```