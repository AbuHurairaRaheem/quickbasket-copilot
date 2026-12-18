# Setup implementation evidence

Date: 2026-12-18. Branch: setup/project, updated from merged planning baseline 98957b5. Full setup spec and tasks are in SETUP-PLAN.md; no feature implementation is imported here.

## Environment and dependencies

Python 3.13.7, isolated repository `.venv`; all five required packages installed there. LangChain 1.7.0, LangGraph 1.3.4, langchain-google-genai 4.6.0, python-dotenv 1.2.4 and pytest 9.2.0. Exact transitive versions are frozen in requirements.txt. `python -m pip check` reports no broken requirements.

## Red stage before implementation

```
.\.venv\Scripts\python.exe -m pytest -q
ERROR tests/test_setup.py
ModuleNotFoundError: No module named 'tests.fakes'
1 error during collection in 1.98s
```

Required dependencies were already installed. Missing fake/config implementation, rather than absent libraries or a real-model call, caused this failure. Tests and environment fixtures were written first and are committed before application/fake code.

## Student-reported checks

During setup work, the student reported that the three No AI checks were completed successfully and configured a key privately in ignored .env. No key was printed or copied to source. The report arrived before this new configuration command was implemented, so it is retained as a user report, not fabricated execution evidence for this new revision. Automated and real-command results below will identify what actually ran after implementation.

## Scripted fake implementation

Four S6 tests pass with the real create_agent runtime, offline: a fictional tool actually executes and its ToolMessage reaches the next fake invocation; instances remain separate; exhausted scripts fail explicitly; received histories are copied. Initial mixed AIMessage/string field validation raised an AttributeError; normalization to owned AI messages before validation fixed it without weakening tests.
