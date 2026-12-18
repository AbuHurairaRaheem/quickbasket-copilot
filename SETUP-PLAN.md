# Setup plan: required Python project

- Spec: TECH-REQUIREMENTS.md sections 1-3, S1-S7; exact contracts in section 4.
- Guide: Part 5. Setup has no feature spec folder; the supplied technical requirements serve as its spec.
- Choice: Python 3.13, pip, repository-local `.venv`, exact frozen requirements.txt.
- Status: software implementation and automated/real-model checks pass on setup/project; PR #3 records delegated review/merge. Independent student final-revision checks remain separately unconfirmed.

## 1. Required outcomes and acceptance criteria

| ID | Given / When / Then |
|---|---|
| S1-a | Given a clean Python 3.12/3.13 checkout, when dependencies are installed into .venv, then langchain 1.x >=1.7, langgraph, langchain-google-genai, python-dotenv and pytest are present, with exact versions frozen and no global install. |
| S1-b | Given the index cannot satisfy S1, when installation fails, then record the actual error and ask user/lead; never silently lower the contract or edit the supplied requirements. |
| S2-a | Given the repository root, when paths/imports are checked, then copilot/ is top-level beside tests/, data/, evals/ and specs/; runtime logs/ is ignored. |
| S3-a | Given process environment settings and a different .env, when settings load, then explicit environment wins and secrets never appear in tracked source/logs. |
| S4-a | Given isolated MODEL/key/rate settings, when get_model() uses a patched factory, then it selects exactly that model, a few retries and an in-memory requests/minute limiter, with no temperature argument. |
| S4-b | Given missing/blank key or MODEL, or invalid/nonpositive REQUESTS_PER_MINUTE, when configuration runs, then return a clear short error without provider invocation, key exposure or traceback. |
| S4-c | Given STORE_TODAY=2026-12-21, when store_today() runs, then return that ISO text; honor another explicit valid test date and reject malformed dates. |
| S5-a | Given the student's verified free model/key, when python -m copilot.config runs, then make one real invocation and print its reply; a missing key fails clearly. This is a manual check, never a unit-test call. |
| S6-a | Given scripted text/tool-call responses, when the fake is passed to create_agent, then bind_tools works, a tiny test tool executes, and subsequent recorded messages include its ToolMessage. |
| S6-b | Given two fakes, when one consumes its script, then the other's script/history is unchanged; exhaustion fails usefully without a real-model fallback. |
| S7-a | Given supplied data, when loaded, then counts are 25 orders and 20 products and policies are readable. |
| S7-b | Given no key, .env loading or network, when setup tests run, then data, environment and fake-agent/tool loop tests all pass; date/data tests alone are not complete setup. |

## 2. Files and contracts

| File | Work |
|---|---|
| requirements.txt | All five required packages, exact pip freeze; optional packages deferred |
| copilot/__init__.py | Top-level package |
| copilot/config.py | get_model(), store_today() and real-check module entry; only real-model constructor |
| tests/__init__.py | Local package marker if needed for unambiguous tests.fakes import |
| tests/fakes.py | Scripted chat model, bind_tools, copied input histories and no network |
| tests/test_setup.py | Every setup criterion including actual agent/fake tool loop |
| tests/conftest.py | Isolated environment, blocked unintended network and temporary test output |
| .env.example, .gitignore | Supplied unchanged; local .env and .venv ignored |

get_model uses init_chat_model, configured MODEL/key, a few retries and InMemoryRateLimiter with requests/minute converted to requests/second and a non-bursting bucket. Omit temperature. Validate before provider initialization. Exact model name/free quota must be verified privately; the example value is not proof of availability.

The fake is a minimal custom BaseChatModel checked against installed APIs. It supports scripted text and named tool-call AI messages, bind_tools and recording every received message list. Triage structured output is deferred with the bonus. Automated tests patch the provider or use the fake and never read a real .env or need a key.

## 3. Criterion-to-test mapping

| Criteria | tests/test_setup.py tests / evidence |
|---|---|
| S1-a, S1-b | test_S1a_required_versions plus actual installation evidence; an unavailable version is a blocker, not a fabricated passing test |
| S2-a | test_S2a_package_and_paths |
| S3-a | test_S3a_environment_precedence, test_S3b_private_files_ignored |
| S4-a | test_S4a_model_factory_configuration, test_S4d_rate_limiter |
| S4-b | test_S4b_missing_settings, test_S4e_invalid_rate |
| S4-c | test_S4c_store_date; preserve existing correct date cases |
| S5-a | test_S5a_clear_configuration_error offline; student's actual real reply separately |
| S6-a | test_S6a_fake_inside_agent_calls_tool |
| S6-b | test_S6b_fake_instances_isolated, test_S6c_script_exhausted |
| S7-a | test_S7a_data_counts |
| S7-b | Entire setup suite offline, including fake-agent loop and settings |

## 4. Tasks

Each implementation task is at most 30 minutes. Audit and reuse existing correct work; do not rewrite history to manufacture tests-first evidence.

- [x] SET-01 (S1-S7): Audited preserved setup/date work: existing store_today/date tests are reusable; get_model, required LangChain dependencies, scripted fake, agent/tool-loop test and real module check are missing. No real key is configured. Existing Feature 1 source/history remains separate; no fabricated setup completion.
- [x] SET-02 (S1-S3): Python 3.13.7 and isolated .venv verified; installed langchain 1.7.0, langgraph 1.3.4, langchain-google-genai 4.6.0, python-dotenv 1.2.4 and pytest 9.2.0; all resolved dependencies frozen; pip check passes.
- [x] SET-03 (S2-S7): New setup tests run before implementation: collection fails with ModuleNotFoundError for tests.fakes. Red tests committed before adding model/fake code; private .env disabled and test credentials fictional.
- [x] SET-04 (S6): Scripted fake implemented; all four S6 tests pass, including a real create_agent/tool loop, separate scripts/histories, exhaustion and defensive history copies. Mixed text/message scripts are normalized before validation.
- [x] SET-05 (S3-S5): Validated configured model factory, non-bursting limiter, retries and secret-safe module check implemented; store_today contract preserved. All 37 offline setup cases pass; no temperature override or real model call in tests.
- [x] SET-06 (S1-S7): All 37 setup cases pass offline, pip check passes, supplied fixtures/contracts are unchanged, Python parses and the complete implementation diff is reviewed. One separate real configuration invocation also succeeds; see SETUP-VERIFICATION.md.
- [ ] SET-07 (S3/S5/S7, student No AI): Student reported all three checks completed during implementation and privately configured settings. Preserve that self-report; because it preceded this new module revision, an independent rerun on the final revision is not confirmed. Agent verification of the new real reply/missing-key handling/offline suite is recorded separately, not relabeled No AI work.
- [ ] SET-08 (workflow): PR https://github.com/AbuHurairaRaheem/quickbasket-copilot/pull/3 opened with genuine evidence; review exact current diff/tests and merge if eligible under delegated authority. Completion is the verified GitHub merge/local-main update, not a pre-merge checkbox claim; independent assessments remain separate.

## 5. Dependencies and commands

Merge reviewed whole-app planning first. Complete remaining setup, then audit/integrate Feature 1 with its preserved tests-first history and PR. Reconcile branches using normal merges; no force-push, deletion or fabricated chronology. Feature 2 depends on full fake-agent setup and merged store contracts. S8 CI is bonus and deferred.

From an activated venv: python -m pip install -r requirements.txt; python -m pytest; python -m copilot.config. PowerShell can invoke .\.venv\Scripts\python.exe directly if activation is blocked. No machine execution-policy change or secret disclosure is needed.
