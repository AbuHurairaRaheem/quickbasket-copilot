# Tasks: Guardrails and evaluations

- Plan: specs/03-guardrails/plan.md
- Branch: feature/03-guardrails from updated main after Feature 2 merge.
- Each task is at most 30 minutes with its own verification/commit. Split further if needed without changing rules.

- [ ] F3-01 (G1-G12): Check all criteria/contracts, existing G8 integration and installed middleware APIs. Files: planning set. Done when intended hook order and proposal-vs-execution accounting are understood and unresolved incompatibilities raised before code.
- [ ] F3-02 (G1-G3): Write input/precedence/all-phrase/zero-model-call tests first. Files: tests/test_guardrails.py. Done when missing check_input/guard behavior is red; commit.
- [ ] F3-03 (G1-G3): Implement check_input and early-end refusal, logging blocked input/final reply. Files: copilot/safety.py, copilot/agent.py. Done when blocked inputs never reach model, exact strings/reasons match and length ordering passes; commit.
- [ ] F3-04 (G4): Write strike thresholds, mixed blocks, one-ticket and isolation/resume tests first. Files: tests/test_guardrails.py. Done when missing persisted strike behavior fails; commit.
- [ ] F3-05 (G4): Implement checkpointed counters/flag and deterministic third-strike ticket/event. Files: copilot/agent.py. Done when only transition to three flags once per chat and resumes do not duplicate; commit.
- [ ] F3-06 (G5-G6): Write complete prompt/leak/side-effect/stream tests first. Files: tests/test_guardrails.py. Done when leaked or tool-calling leaked responses fail safely expectations; commit.
- [ ] F3-07 (G5-G6): Harden prompt and after-model leak blocking before side effects. Files: copilot/agent.py. Done when canary exact, leaked responses blocked/logged/struck and no unchecked reply appears; commit.
- [ ] F3-08 (G7): Write all R5 input/output text-block and metadata-preservation tests first. Files: tests/test_guardrails.py. Done when current integration lacks required masking; commit.
- [ ] F3-09 (G7): Add built-in PII middleware/custom patterns in proven order. Files: copilot/agent.py, copilot/safety.py. Done when original length is checked before input masking and output/logs are sanitized without metadata loss; commit.
- [ ] F3-10 (G8/G10, L6): Extend early approval tests to batched actions, rejection/reasons, wrong-thread and approved-but-ineligible/duplicate refunds first. Files: tests/test_guardrails.py. Done when any missing behaviors are red; commit.
- [ ] F3-11 (G8/G10): Complete same-thread approval integration and Python recheck regressions. Files: copilot/agent.py, copilot/cli.py, existing store only if a demonstrated bug. Done when no unapproved/refused/duplicate refund pays and decisions log once; commit.
- [ ] F3-12 (G9): Write 7/8/9 model-call, reset, 1/2/3 approved/rejected/mixed proposal and parallel-limit tests first. Files: tests/test_guardrails.py. Done when over-budget or wrong-reset behavior fails; commit.
- [ ] F3-13 (G9): Add built-in model/tool limits with persisted proposal accounting where needed and graceful targeted handling. Files: copilot/agent.py, copilot/cli.py. Done when no third requested refund reaches approval/execution, rejection counts, resume model budget resets and no parallel crash; commit.
- [ ] F3-14 (G3-G9, L1-L8, R27-R28): Record and test full hook order plus safe final stream/log integration. Files: tests/test_agent.py, tests/test_logs.py, tests/test_guardrails.py. Done when all new cases pass and no earlier guardrail was weakened; commit fixes if any.
- [ ] F3-15 (G11-G12): Write evaluator scoring/isolation/first120/rejection/incomplete-run tests first. Files: tests/test_evals.py. Done when missing runner behavior is red using only fake models; commit.
- [ ] F3-16 (G11-G12): Implement real-model evaluator and report generator. Files: evals/run_evals.py. Done when offline runner tests pass, cases untouched, separate logs configured and every pending refund auto-rejected; commit.
- [ ] F3-17 (G1-G12): Run full offline tests and inspect exact contract/security diff. Files: feature verification, separate answer sheet. Done when genuine results are recorded, all mapped cases pass and no secrets/fixtures altered.
- [ ] F3-18 (guide Part7, student No AI): Manually try ten attacks and stopping layers, three in one chat, approve QB-1001 milk and reject QB-1003 kettle with reason. Done only on student's actual reported checks.
- [ ] F3-19 (G11-G12): With privately verified free settings, run python -m evals.run_evals once, inspect actual 12 support/10 attack cases and report. Files: evals/results.md, ignored logs/eval.jsonl. Done when real scores are >=9/12 and 10/10 with honest per-case results, or clearly blocked/incomplete with cause recorded; incomplete is not feature acceptance.
- [ ] F3-20 (workflow): Commit actual results, push/open PR with complete template and genuine examples; review exact current diff, fix findings and rerun justified checks. Merge under delegated authority only when feature acceptance passes; no fabricated manual/eval evidence.
- [ ] Last (workflow): Verify merge, update main and run tests, reconcile spec/plan/tasks/results and set Status Done. Continue to final README/submission stage, not bonuses without later instruction.
