# Tasks: Store tools and privacy

- Plan: specs/01-store-tools/plan.md
- Each task is intended to fit within 30 minutes. No AI/student-only reviews remain pending until confirmed.

- [x] 1 (R1-R18): Commit spec, plan and tasks before code. Spec 4034daa and plan/tasks 51bee8e committed; student independent spec review remains pending.
- [x] 2 (R1-R18, S4 prerequisite): Write all acceptance tests and offline fixtures; freeze installed Feature 1 dependencies. Observed two collection errors, missing copilot package, before implementation; red tests committed separately.
- [x] 3 (R5, S4 prerequisite): Implement package, store_today and mask_pii. Seven date/data tests pass; direct phone/email/CNIC/card/preservation checks pass; complete parametrized privacy suite runs after Store exists.
- [x] 4 (R1-R4, R6, R18): Implement store loading, normalized order lookup and product search with copies. Lookup/search/privacy/date selection: 57 passed, 100 deselected; commit.
- [x] 5 (R7-R14): Implement centralized refund checks and safe issuance. All 59 refund cases pass, including all category/reason combinations, deadlines, direct refusals, duplicates and numbering; commit.
- [x] 6 (R15-R18): Implement validated tickets and independent copy-safe lists. Full suite: 157 passed; includes all 24 category/priority combinations and independent, copy-safe action records; commit.
- [x] 7 (R1-R18): Run full suite, run six guide demonstrations as automated checks, verify unchanged fixtures and document actual output. Final suite: 159 passed; all six examples match; pip check passes; supplied contracts/data/templates unchanged.
- [ ] 8 (workflow, student): Independently review spec and every changed line; perform the six No AI manual examples. Done when student reports actual completion; no substitute AI evidence.
- [x] 9 (workflow): Push and open a draft Feature 1 PR against the setup branch, recording actual test output and pending setup/review. PR: https://github.com/AbuHurairaRaheem/quickbasket-copilot/pull/1 (draft, not merged).
- [ ] Last (workflow, student): Resolve setup prerequisites, review and merge the feature, update main and run tests. Set spec Status Done only after actual merge; record PR link and personal notes in the separate answer sheet.
