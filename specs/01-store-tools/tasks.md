# Tasks: Store tools and privacy

- Plan: specs/01-store-tools/plan.md
- Branch: preserve feature/01-store-tools and its red-before-code history; reconcile after remaining setup merges.
- Existing 159-case suite passed on that separate branch on 2026-12-18; this document describes the next audit/integration work, not deleted or re-created history.
- Each implementation task is at most 30 minutes; use genuine failing tests before any newly missing behavior. Do not mark integration complete merely because the planning PR merges.

- [ ] F1-01 (R1-R18, workflow): After setup completion, compare preserved code/tests/history with every criterion and this complete app plan. Files: this set, existing implementation/evidence. Done when gaps and already-proven behavior are accurately recorded without rewriting chronology.
- [ ] F1-02 (R1-R18, workflow): Reconcile updated main/setup and preserved feature branch using normal merges. Files: actual conflicting docs/config/tests only. Done when no code/history is lost, full setup contracts remain present and feature diff excludes unrelated work.
- [ ] F1-03 (R1-R6): Audit order/PII/search tests, add missing boundary cases first if needed. Files: tests/test_store.py. Done when every R1-R6 criterion is tested; any new gap has a failing committed test before correction.
- [ ] F1-04 (R1-R6): Audit/correct normalization, enriched copies, phone/note masking and capped search. Files: copilot/store.py, copilot/safety.py. Done when all lookup/privacy/search tests pass, supplied fixtures unchanged; commit only needed fixes.
- [ ] F1-05 (R7-R14): Audit/add missing refund tests first: full category/reason matrix, days 0/1/2 and 6/7/8, historical price, stale check, duplicate and refusal numbering. Files: tests/test_store.py. Done when all criteria have tests and any discovered bug is red before correction.
- [ ] F1-06 (R7-R14): Audit/correct eligibility and issuance using shared validation. Files: copilot/store.py. Done when all refund tests pass, direct issue rechecks rules and rejected attempts change no records/IDs; commit needed fixes.
- [ ] F1-07 (R15-R18): Audit/add missing ticket boundaries/categories/priorities/order validity and state-copy/isolation tests first. Files: tests/test_store.py. Done when all criteria are covered and discovered bugs reproduce before correction.
- [ ] F1-08 (R15-R18): Audit/correct ticket validation, consecutive IDs and instance-owned copy-safe records. Files: copilot/store.py. Done when ticket/isolation tests pass and no globals expose action state; commit needed fixes.
- [ ] F1-09 (R1-R18): Run all setup/store tests, six guide examples and source-fixture comparison; document actual results. Files: specs/01-store-tools/verification.md, separate answer sheet. Done when all mapped tests and expected examples pass with no model/network and all source data/contracts unchanged.
- [ ] F1-10 (guide Part6/7, student No AI): Independently check spec and perform six calls: QB-1001, QB-1018 note, QB-1003 day7 kettle, QB-1004 day8, QB-1002 fresh day2 and phone masking. Done only after genuine student confirmation; delegated agent review is recorded separately.
- [ ] F1-11 (workflow): Update existing PR #1 to the appropriate merged base, use complete template/real evidence, inspect the full current diff against required docs and user instructions, fix findings, rerun justified checks and merge if eligible under user authority. Done when actual merge verified; no invented student-only evidence.
- [ ] Last (workflow): Update local main, run all tests, reconcile spec/plan/tasks/evidence and set feature Status Done only after implemented/verified feature merge. Feature 2 follows this completed stage.
