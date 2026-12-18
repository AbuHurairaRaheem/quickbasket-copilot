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

## Final automated and real-command checks

```
.\.venv\Scripts\python.exe -m pytest -q
37 passed in 6.31s

.\.venv\Scripts\python.exe -m pip check
No broken requirements found.
```

All unit tests disable private dotenv loading, remove real model-key variables and block socket connections. Test configuration uses patched model factories or the scripted fake; no unit test calls a real AI. One subprocess test verifies the actual config module exits 1 with a clear GOOGLE_API_KEY error and no traceback when the key is empty. Separate mocked tests verify one invocation on success and generic secret-safe handling of provider/factory errors.

One separately authorized real command ran after implementation with the student's privately configured settings, outside pytest:

```
MODEL=google_genai:gemini-3.1-flash-lite
REQUESTS_PER_MINUTE=6
python -m copilot.config
The QuickBasket model connection is working successfully.
exit code: 0
stderr: empty
```

No actual API-key value is included in this file. Process output was captured and scrubbed of configured key values before display; the local capture is inside ignored .venv. The app's error handling itself also avoids exposing raw provider exception text. This successful request verifies the configured model connection, not a quota guarantee or the student's independent work.

Source review confirms configuration constructs models only in copilot/config.py, takes MODEL from the environment, supplies retries and a requests/minute limiter with bucket 1, never overrides temperature and preserves the earlier store_today contract. Fake state is instance-owned and script exhaustion never falls back to a real model. All supplied data/policies/evals/requirements/templates remain unchanged from the starter snapshot.

The student's earlier self-report is retained above; independent final-revision checks are not invented. Software review/merge under delegated authority is separate from assessment sign-off. Feature 1 code and its PR remain preserved and unmerged pending the next audit/integration stage.

Setup implementation PR: https://github.com/AbuHurairaRaheem/quickbasket-copilot/pull/3. Its actual reviewed head, check inspection, review findings and merge outcome are recorded in the GitHub timeline, not pre-claimed here.
