# Setup plan: pip and .venv

Spec: TECH-REQUIREMENTS.md sections 1-3, S1-S7, exact setup contracts in section 4.
Branch: `setup/project`.
Status: Proposed for student review. No application code written.
This is setup planning, not a feature spec folder.

## Scope and order

1. Preserve the supplied starter kit in its local initial commit, connect origin, then work on `setup/project`. Merge the existing remote README history into this branch; publish through a PR without replacing remote main.
2. Fill AGENTS sections 1-12, preserve section 13 exactly, and present these rules for student review.
3. Create a project-local Python 3.13 `.venv`. This prepares the environment only; no global package installs.
4. After Part 2/lead status and student OK for this plan, install the assignment's five required packages within `.venv` and freeze resolved versions to `requirements.txt`.
5. Write setup tests before implementation, run them to observe expected missing-code failures, and commit the tests.
6. Implement the scripted fake model, check it inside a real `create_agent` tool loop, and commit that completed task.
7. Implement environment settings and the configuration check, make setup tests pass and commit that completed task.
8. Copy `.env.example` to ignored `.env` only if `.env` does not exist. Student enters the key privately and verifies the exact free model/rate limit. No real-model call during automated tests.
9. Student completes all three No AI manual setup checks, reviews the actual diff and fills personal PR-template sections.
10. Push setup branch, open the PR with real results, then student review/merge before Feature 1.

## Files

| File | Purpose |
|---|---|
| AGENTS.md | Project working rules; section 13 unchanged |
| PROJECT-PLAN.md | Every guide step and its evidence/student checkpoint |
| SETUP-PLAN.md | This setup plan and task list |
| requirements.txt | Exact dependency versions from the isolated environment |
| copilot/__init__.py | Top-level importable application package |
| copilot/config.py | `get_model()`, `store_today()` and `python -m copilot.config` |
| tests/__init__.py | Importable local tests package |
| tests/fakes.py | Scripted chat model with tool binding, call recording and no network |
| tests/test_setup.py | Requirement-based setup tests |
| .env | Local private settings, ignored and never committed |

## Functions and behavior

- `store_today() -> str`: load settings without overriding process environment and return the configured ISO date; the supplied store date is 2026-12-21.
- `get_model()`: require nonempty GOOGLE_API_KEY and MODEL, validate REQUESTS_PER_MINUTE, create only the configured model with a few retries and an in-memory limiter (requests/minute converted to requests/second, bucket size 1). Omit temperature entirely.
- Configuration entry point: make one real invocation and print its reply, or print a short useful configuration/provider error with a nonzero exit status and no exposed key/traceback.
- Scripted fake model: accept text and AI messages/tool calls, record a copy of each message list, support `bind_tools`, work in `create_agent`, fail clearly when script is exhausted. Any optional structured-output support must also remain offline.

## Test plan

| Criterion | Check |
|---|---|
| S7 data | Supplied files parse and contain exactly 25 orders and 20 products; policies exist |
| S6/S7 tool loop | Fake requests a tiny test tool, agent runs it, fake receives the ToolMessage and returns a scripted final reply |
| S3/S7 environment | Settings use monkeypatched environment values; tests explicitly disable dotenv discovery/loading so local secrets never affect tests |
| S4 validation | Missing/blank key and model fail clearly without initializing a provider |
| S4 arguments | Monkeypatch model factory; assert configured model, key, retries, limiter and absence of temperature |
| S4 rate | Invalid/nonpositive REQUESTS_PER_MINUTE fails clearly; valid configured rate yields the required limiter settings |
| S5 entry point | Exercise missing-configuration handling offline; the student independently runs the real-reply check |
| S6 isolation | Separate fake instances have separate scripts/call histories and exhaustion is explicit |

Automated setup checks never need the Internet, a model key or `.env`. They are not evidence that the student's No AI checks occurred.

## Tasks (each at most 30 minutes)

- [x] 0 (S1-S3): Inspect kit, Python and remote; preserve starter snapshot and create setup branch. Done when baseline exists and branch is `setup/project`.
- [ ] 1 (workflow): Fill AGENTS and assignment tracker, present setup plan. Done when student has reviewed rules and agreed to this concrete plan; commit rules and plan separately from code.
- [ ] 2 (S1): Create `.venv`, install required packages after plan approval, freeze exact versions. Done when executable and package paths are inside `.venv` and required versions satisfy S1.
- [ ] 3 (S7): Write requirement-based setup tests only. Done when they run and fail for missing implementation; commit red tests.
- [ ] 4 (S6): Implement fake model and package markers. Done when the scripted agent/tool loop and isolation checks pass; commit.
- [ ] 5 (S3-S5): Implement settings, limiter, configured model factory and check command. Done when all offline setup tests pass and error handling exposes no key; commit.
- [ ] 6 (S3): Prepare ignored local settings. Done when `.env` and `.venv` are ignored, the student fills private values, and staged files contain neither.
- [ ] 7 (S5/S7, student No AI): Run real reply, missing key and Wi-Fi-off test checks. Done when student reports actual results; do not generate substitute evidence.
- [ ] 8 (workflow): Review/push setup PR using complete template and actual test output. Done when student self-review and merge are confirmed, local main passes and PR link is recorded.

## Proposed commands

Run in PowerShell from `D:\huraira_s documents\BOOTcamp\Quick-basket\quickbasket-copilot`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install 'langchain>=1.7,<2' langgraph langchain-google-genai python-dotenv pytest
python -m pip freeze > requirements.txt
python -m pytest
python -m copilot.config
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` in place of `python` in each command. Do not alter machine execution policy just to activate.
If the package index does not provide a version satisfying S1, record that result and ask the lead about the requirement; do not silently install a lower version or change the supplied contract.

## Risks and checkpoints

- Git found an existing initial README commit on remote main. It has been preserved in the setup branch alongside the local starter baseline; generated changes stay on the setup branch and reach main through a PR.
- No key is available yet; tests and preparation can be offline, but real-model checks/evals cannot be claimed.
- Network restrictions may affect Git/pip. Record actual failures and request only the access needed.
- Student-only reviews, understanding answers and manual checks remain pending until confirmed, as requested by the assignment.
