# Feature 1 verification

## Tests before implementation

2026-12-17, project `.venv`, Python 3.13.7:

```
python -m pytest -q --basetemp=.venv/pytest-tmp
ERROR tests/test_setup.py: ModuleNotFoundError: No module named 'copilot'
ERROR tests/test_store.py: ModuleNotFoundError: No module named 'copilot'
2 errors during collection
```

Expected red stage: no application code existed. Spec and plan/tasks were already committed. The sandbox also prevented pytest cache creation; subsequent verification will use approved access for temporary/cache files rather than change test assertions.

## Remaining verification

Full results and guide examples will be added after implementation. Student independent review, No AI manual checks and PR merge remain pending.
