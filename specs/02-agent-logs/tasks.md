# Tasks: Support chat agent and logs

- Plan: specs/02-agent-logs/plan.md
- Branch: feature/02-agent-logs, from updated main after setup and Feature 1 merges.
- Every implementation task is at most 30 minutes; each has its own check and commit. Planning PR does not tick implementation tasks.

- [ ] F2-01 (R24-R29, L1-L8): Reconcile reviewed criteria with exact contracts and installed APIs. Files: this planning set. Done when full criterion/test map is checked, cross-feature G8 identified and missing requirements queried before code.
- [ ] F2-02 (L1-L4): Write log serialization/field/privacy/truncation/secret tests only. Files: tests/test_logs.py. Done when tests genuinely fail before log implementation; commit red tests.
- [ ] F2-03 (L1-L4): Implement log_event, recursive masking/secret exclusion and append behavior. Files: copilot/logs.py. Done when those tests pass and no raw sensitive output exists; commit.
- [ ] F2-04 (L7-L8): Write summary and logs-CLI tests first. Files: tests/test_logs.py. Done when exact keys/counts, missing/short log and last20 tests are red; commit.
- [ ] F2-05 (L7-L8): Implement summarize_logs and logs CLI. Files: copilot/logs.py, copilot/cli.py. Done when summary/recent-output tests pass; commit.
- [ ] F2-06 (R24-R26, R29): Write all five wrapper/prompt/model-injection/memory tests. Files: tests/test_agent.py. Done when new behaviors are red using the offline fake; commit.
- [ ] F2-07 (R24-R26, R29): Implement typed wrappers, TOOL_NAMES, policy prompt and create_agent with injected model/saver. Files: copilot/agent.py. Done when tool outputs, prompt and isolated-history cases pass; commit. Do not expose interactive refund chat before F2-13.
- [ ] F2-08 (L2-L5, R28): Write middleware timing/error/thread/duplicate-event tests. Files: tests/test_agent.py. Done when failures expose missing middleware; commit.
- [ ] F2-09 (L2-L5, R28): Implement logging and safe ordinary tool-error recovery without swallowing interrupts. Files: copilot/agent.py, copilot/logs.py. Done when success/failure logs and continued chat pass; commit.
- [ ] F2-10 (R27): Write terminal new/exit, progress-only and final-message tests first. Files: tests/test_agent.py. Done when red cases cover fresh IDs and no unchecked tokens; commit.
- [ ] F2-11 (R26-R28): Implement terminal chat adapter. Files: copilot/cli.py. Done when fake-model CLI tests pass; release refund-capable chat only together with F2-13.
- [ ] F2-12 (R24-b, L3-b, L6, G8): Write real pause/same-thread-resume, approve/reject/no-payment and no duplicate-event tests first. Files: tests/test_guardrails.py, tests/test_agent.py. Done when absence of approval fails the tests; commit.
- [ ] F2-13 (R24, L6, G8 dependency): Add built-in staff approval plus CLI decision/reason logging. Files: copilot/agent.py, copilot/cli.py. Done when no refund precedes approval, reject pays nothing and resume remains same thread; commit.
- [ ] F2-14 (R24-R29, L1-L8): Run all offline tests, inspect complete diffs and document actual evidence. Files: feature verification, separate answer sheet. Done when every mapped case passes and supplied files/secrets remain protected; commit.
- [ ] F2-15 (guide Part7, student No AI): Run the five-message chat, reset, complaint ticket, logs summary/last20 and phone-leak search; check actual language behavior. Done only on student's actual confirmation, not generated evidence.
- [ ] F2-16 (workflow): Push/open one feature PR using complete template, real test output and honest pending checks. Review its exact current diff against all sources, fix findings, rerun affected checks and merge if eligible under user authority. Done when merge verified; no invented student assessment completion.
- [ ] Last (workflow): Update main, run full tests, reconcile spec/plan/tasks/evidence and set feature Status Done only after implementation/verification/feature merge. Next feature begins after this stage; unresolved user-only checks remain explicitly recorded.
