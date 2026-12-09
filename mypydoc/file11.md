# Chapter 11: Testing Your Code

## Overview
This chapter introduces automated testing in Python using `pytest`, a popular third-party testing tool. It shows how to write and run tests for functions and classes so you can verify behavior, catch regressions, and confidently improve code as projects grow.

## Key Concepts
- **Testing purpose**: Tests prove that code behaves as expected for the inputs it is designed to handle. They help prevent new changes from breaking existing functionality and catch bugs before users do.
- **Third-party packages and `pip`**: Python’s standard library is powerful, but many useful tools come from external packages. **`pip`** is Python’s package installer used to install and update third-party libraries like `pytest`.
- **Updating `pip`**: The command `python -m pip install --upgrade pip` updates `pip`. Using `python -m pip` ensures the module runs with the intended Python interpreter.
- **Installing `pytest`**: `python -m pip install --user pytest` installs pytest for the current user. The `--user` flag avoids system-wide installation; if needed, users can try without it.
- **Unit test**: A **unit test** checks one specific aspect of a function’s behavior. It is a small, focused verification.
- **Test case**: A **test case** is a collection of unit tests that together show a function works across the situations it should handle.
- **Full coverage**: **Full coverage** means tests cover the full range of ways a function can be used. It is ideal but can be impractical for large projects; testing critical behaviors is often a good starting point.
- **Test file and function naming**: Pytest discovers tests in files named starting with `test_`. Test functions must also begin with `test_`. Descriptive names help you understand failures in reports.
- **Assertions**: An **assertion** is a claim that a condition is true. If the condition is true, the test passes; if false, the test fails.
- **Passing and failing tests**: A **passing test** confirms expected behavior. A **failing test** indicates a mismatch between expected and actual behavior (or an error in code), helping locate problems.
- **Responding to failures**: When a test fails, do not change the test to make it pass unless the test itself is wrong. Instead, fix the code causing the failure.
- **Testing classes**: Class tests verify method behavior by creating instances and asserting expected outcomes. They help ensure refactoring or new features do not break existing behavior.
- **Common assertion patterns**: Tests can assert equality/inequality, truthiness, falsiness, and membership in collections (e.g., item in a list).
- **Fixtures**: A **fixture** is a reusable setup function decorated with `@pytest.fixture`. Pytest runs it automatically and passes its return value to test functions whose parameter names match the fixture name. Fixtures reduce repetition and make tests easier to maintain.
- **Decorators**: A **decorator** (like `@pytest.fixture`) modifies how a function behaves. You can use decorators from libraries before learning to write your own.

## Code Patterns
Installing and running pytest:
```python
# Terminal commands
python -m pip install --upgrade pip
python -m pip install --user pytest
pytest
```

A function and a passing test:
```python
# name_function.py
def get_formatted_name(first, last, middle=''):
    """Generate a neatly formatted full name."""
    if middle:
        full_name = f"{first} {middle} {last}"
    else:
        full_name = f"{first} {last}"
    return full_name.title()
```

```python
# test_name_function.py
from name_function import get_formatted_name

def test_first_last_name():
    formatted_name = get_formatted_name('janis', 'joplin')
    assert formatted_name == 'Janis Joplin'
```

Testing a class and using a fixture:
```python
import pytest
from survey import AnonymousSurvey

@pytest.fixture
def language_survey():
    question = "What language did you first learn to speak?"
    return AnonymousSurvey(question)

def test_store_single_response(language_survey):
    language_survey.store_response('English')
    assert 'English' in language_survey.responses
```

## Important Details / Gotchas
- **Test discovery rules matter**: If files or functions don’t start with `test_`, pytest won’t run them automatically.
- **Run tests with `pytest` command**: Running a test file directly usually produces no output because test functions aren’t called manually. Use `pytest` in the directory (or `python -m pytest` if the command isn’t found).
- **Descriptive test names help debugging**: Long, clear names make test reports readable and show which behavior failed.
- **A failing test is useful information**: Pytest output shows where the failure occurred, the exception type, and a summary. Read the traceback to identify the broken behavior.
- **Don’t “fix” tests to hide bugs**: Changing assertions to match broken output can mask real problems and break callers relying on the intended behavior.
- **Make parameters optional carefully**: When extending functions (e.g., adding a middle name), preserve backward compatibility by using default values and conditional logic.
- **Fixtures reduce duplication but aren’t mandatory**: For small test suites, repeated setup is acceptable. Use fixtures when repetition grows or setup is complex.
- **One fixture per matching parameter**: A test parameter with the same name as a fixture receives the fixture’s return value automatically.

## Key Takeaways
- Use `pytest` to automate testing of functions and classes and get fast feedback on code changes.
- Structure tests as focused unit tests with clear names and meaningful assertions.
- Interpret test output to diagnose failures, then fix the code rather than weakening tests.
- Write tests for critical behaviors first, expanding coverage as projects grow.
- Use fixtures to share setup code across tests and keep test files clean and maintainable.
- A healthy test suite increases confidence when refactoring and makes collaboration easier.
