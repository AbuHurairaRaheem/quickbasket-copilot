# Required-app planning review

Date: 2026-12-18. Reviewer: AI agent under the user's explicit authority to review and conditionally merge PRs. This is not the student's No AI assessment or a claim of implemented feature completion.

## Scope and source check

Reviewed all required planning against the supplied 24-page assignment PDF, 5-page client brief PDF, 7-page technical PDF, original answer-sheet DOCX, Markdown contracts, policies, data/eval fixtures, template headings and the user's latest instructions. Current scope is setup plus Features 1-3; bonuses are deferred.

Root AGENTS.md plus all nine feature spec/plan/tasks files are present in the required separate directories. Setup uses TECH-REQUIREMENTS S1-S7 as its supplied spec and SETUP-PLAN.md as its acceptance/test/task plan. PROJECT-PLAN.md maps every guide part including independent checks, README, final questions, demonstration and submission. No extra root spec/plan/tasks or bonus directory is created.

## Findings corrected before PR publication

| Finding | Resolution |
|---|---|
| Missing Feature 2 and 3 planning | Complete required specs, architectural/test plans and small ordered tasks added for both. |
| Earlier workflow let partial setup precede Feature 1 without completing setup | Future execution explicitly completes remaining setup, then audits/integrates preserved Feature 1, then Features 2 and 3. Existing history is not rewritten or described as retrospectively planned. |
| A compressed Feature 1 test table could obscure criterion coverage | Expanded to an explicit row for every one of its 38 criteria. |
| Two Feature 3 plan headings differed from the supplied template | Restored exact Data and Functions headings; every feature spec/plan now retains exact template headings. |
| Refund approval/logging crosses Feature 2 and 3 | First runnable refund-capable chat already requires G8 staff approval; Feature 3 completes all security integration and tests. No unsafe interim chat is planned. |
| Refund proposal quota could omit rejected requests or count resumed calls twice | Plan retains required built-in limiter plus checkpointed proposal accounting if needed; tests cover approve/reject/mixed, resume, parallel calls and new chats. |
| A leak check could run after a dangerous tool call or expose partial output | Explicit before-side-effect leak termination, metadata-preserving ordinary masking and checked final-state output are required and tested. |
| Prior missing-Part-G claim did not match current supplied files | Corrected: current guide and DOCX use Parts A-F; no missing questions invented. |

## Automated document checks

Results from a temporary read-only Python validator (not application tests):

```
01-store-tools: 18 rules, 38 criteria explicitly mapped; template/task checks PASS
02-agent-logs: 14 rules, 26 criteria explicitly mapped; template/task checks PASS
03-guardrails: 12 rules, 26 criteria explicitly mapped; template/task checks PASS
All 44 required R/L/G rules and S1-S7 covered
90 feature criteria plus 12 setup criteria
Fixed AGENTS contract, 21 phrases, exact refusal/canary PASS
Supplied contracts/data/policies/evals/templates unchanged; required layout PASS
No application/test source imported into planning branch
```

Checks also require unique acceptance IDs, Given/When/Then wording, at least three edge cases per feature, explicit criterion-to-test mappings, pending implementation task checkboxes and bounded tasks with Done when checks. Supplied fixture/contract equality is checked against starter commit 953b3e7. All tracked paths/text are inspected for unwanted environment/log/generated files and Google-key patterns before commit. Whitespace is checked with git diff --check.

Application pytest is not run on this documentation branch because application/test source is intentionally not imported. The existing 159 passing cases refer only to the preserved Feature 1 branch, verified earlier on 2026-12-18; they are not evidence that setup, agent, guardrails or real evals have been implemented here.

## PR review and merge gate

Before merge, compare the actual PR's changed files with the local reviewed diff, verify its exact current head, inspect any required checks/reviews/merge restrictions and submit a factual review. Same-account self-review can be recorded as a COMMENT rather than pretending GitHub permits author self-approval. Merge only the reviewed head using the user's authorization and without bypassing branch protection. Record actual publication/review/merge in GitHub, not as a fabricated future event here.

Planning acceptance is distinct from runtime acceptance. Actual implementation/model availability, private Gemini settings, real evaluation scores, student No AI checks, personal reflections and lead approval remain future tasks; none are represented as complete. Stop after this planning PR result and wait for implementation instructions.
