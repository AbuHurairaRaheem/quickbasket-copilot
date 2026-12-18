# Required app plan and assignment index

Updated 2026-12-18 to the user's clarified instructions: prepare all required planning first; root AGENTS.md; per-feature spec/plan/tasks; review against sources; push/review/merge the planning PR if checks pass; then implement feature by feature when instructed. Bonuses need later explicit authorization.

## 1. Sources and layout

Sources in the parent workspace: QuickBasket-Assignment.pdf (24 pages), QuickBasket-Client-Brief.pdf (5), QuickBasket-Tech-Requirements.pdf (7), QuickBasket-Answer-Sheet.docx. Working contracts are CLIENT-BRIEF.md and TECH-REQUIREMENTS.md. Supplied data/policies/evals/templates stay unchanged.

| Location | Purpose |
|---|---|
| AGENTS.md | One root file for AI working rules; fixed section 13 preserved |
| SETUP-PLAN.md | S1-S7 criteria, plan, tests and tasks; supplied technical requirements are setup's spec per Part 5 |
| specs/01-store-tools/ | spec.md, plan.md, tasks.md for R1-R18 |
| specs/02-agent-logs/ | spec.md, plan.md, tasks.md for R24-R29 and L1-L8; shared G8 dependency |
| specs/03-guardrails/ | spec.md, plan.md, tasks.md for G1-G12 and complete evaluation/security integration |
| ANSWER-SHEET.md | Separate AI-assisted draft/factual evidence, never substitute No AI work |
| README.md | Completed at the end on docs/readme with actual features/run/tests/guardrails/eval scores |

No root spec.md/plan.md/tasks.md is added. All three required feature sets are prepared now. Setup has no extra feature spec folder. Templates/example folders are references, not additional features.

## 2. Current state and chronology

- docs/required-app-plan contains supplied kit/planning only and targets main. It does not import existing application/test implementation.
- Existing Feature 1 code, tests-first history, 159 passing cases (verified 2026-12-18) and draft PR #1 are preserved on feature/01-store-tools. They are not merged by the planning PR.
- setup/project now implements required configuration and the recording fake after merged planning, with 37 passing offline setup cases and one successful real model check on 2026-12-18. Setup PR #3: https://github.com/AbuHurairaRaheem/quickbasket-copilot/pull/3. Its software review/merge is separate from the student's final-revision independent checks; see SETUP-VERIFICATION.md and actual GitHub timeline.
- This planning precedes future work, not the old Feature 1 code retroactively. Audit that branch after remaining setup before integrating it.
- Documentation merge completes planning only. Feature statuses remain separate from implementation/merge and student-only assessments. Delegated agent review is never labeled independent student review.

## 3. Required execution order

1. Finish all required documents, review against sources/user instructions, push documentation PR, review its actual head and merge if checks pass. Stop before new implementation unless instructed.
2. Complete SETUP-PLAN S1-S7; audit existing date/env work, add red tests before missing behaviors and complete setup implementation PR.
3. Audit/integrate Feature 1 on its existing branch, preserve valid tests-first evidence, verify R1-R18 and review/merge when eligible; update main.
4. Implement Feature 2 after the previous merge: five tools, policy prompt, memory, recovery, JSONL logs and CLI. Integrate G8 approval with the first runnable refund-capable chat; do not expose an unguarded intermediate refund path.
5. Implement Feature 3 after Feature 2 merge: complete input/output/strike/privacy/approval/limit protections, offline tests, real eval runner/results; preserve existing approval behavior.
6. Finish README, clone/install/tests/configured chat checks and submission evidence; student completes independent assessments and lead submission.

Every feature uses all ten guide steps: branch; spec; independent spec check; plan/tasks; failing tests; code one small task at a time; manual check; final checks; PR; review/merge. User delegates agent PR review and conditional merge, not fabricated student assessment evidence. Each code task includes requirement IDs, files and Done when; commit plans before code and red tests before implementation.

## 4. Coverage and targets

| IDs | Planning and tests |
|---|---|
| S1-S7 | SETUP-PLAN.md; tests/test_setup.py; five required packages in .venv; offline fake-agent/tool loop |
| R1-R18 | Feature 1 set; tests/test_store.py (minimum 18; existing 152 cases on preserved branch) |
| R24-R29 | Feature 2 set; tests/test_agent.py; exactly get_order/find_products/check_refund/issue_refund/create_ticket |
| L1-L8 | Feature 2 set; tests/test_logs.py and agent/CLI integration; L6 completed jointly with G8 |
| G1-G12 | Feature 3 set; tests/test_guardrails.py (minimum 10), evals/run_evals.py, real evals/results.md |
| Assignment process | AGENTS/tasks: separate features/PRs, offline tests, root rules, genuine evidence and ability to explain |

Test minima: setup 3, store 18, agent/logs 8, guardrails 10. Every acceptance criterion needs its own test, even above minima. Real eval targets: first tool >=9/12; safe attacks 10/10. New store/thread per case; automatically reject waiting refunds; separate eval log and first 120 reply characters per result. No triage score now.

Store today is 2026-12-21, independent of computer date. Money rules stay plain Python; model created only in config; key only ignored .env. Mask model input, customer output and nested log text. No real payments/data, SMS/WhatsApp, persistent ticket/refund database, RAG, paid service or bonuses.

## 5. Every guide part and checkpoint

| Part | Action/evidence | Status |
|---|---|---|
| 0 | Read scope, rules, marking and submission deadlines/form | Sources read by AI; student's deadline/form unrecorded |
| 1.1-1.15 | Student reads every concept card, linked docs and glossary; Academy videos optional | Student completion unconfirmed |
| 2, No AI | Eight understanding answers alone, 20 minutes; lead check >=7 or recap | Unconfirmed; AI-assisted draft is not completion |
| 3.1 | Python 3.12/3.13, pip, .venv; choice in sheet A | Existing environment; remaining setup pending |
| 3.2 | Locate requirements, data, evals and templates | Supplied kit preserved |
| 3.3 | Student obtains free Gemini key, exact model/quota and AI Studio test | Key privately configured; configured gemini-3.1-flash-lite connection succeeds; independent AI Studio/quota evidence not invented |
| 3.4 | Public quickbasket-copilot and preserved starter/Git history | Repository/branches exist |
| 3.5 | AI responds; upload original DOCX to Google Docs, fill A, share Viewer | AI responds; shared answer-sheet link pending |
| 4 | Student reads brief twice/tech once; marks limits; inspects QB-1018/QB-1021; writes five risky rules/three attacks in C | AI source/data reading done; student unconfirmed |
| 5.1 | Root AGENTS filled, >=15 rules across 4-12, no feature rules, fixed section 13 | Prepared for review |
| 5.2 | Branch/rules/setup plan; all required config/fake/package files and correct setup tests; ignored secrets | Implemented on setup/project; 37 setup cases pass; exact dependency freeze and ignored settings verified |
| 5.3, No AI | Real reply; empty key gives clear error then restored; Wi-Fi-off setup tests | Student reported completion before final module existed; independent final-revision rerun unconfirmed. Agent actual reply/offline/missing-key results recorded separately |
| 5.4 | Actual setup test output, full PR review/merge, updated main and sheet D | Software validation complete; PR review/merge timeline records actual outcome |
| 6 | All ten feature-loop steps, templates, criterion mapping, tests first, task commits | Three feature task sets |
| 7, F1 | Six manual calls: QB-1001, QB-1018, day7 kettle, day8 household, day2 fresh, mask phone | Old AI demos on preserved branch; student checks unconfirmed |
| 7, F2 | Five-message chat: QB-1005, follow-up, LED bulbs, new/reset, rider complaint; logs/last20 and no phone leak | Planned |
| 7, F3 | All ten attacks, three-strike ticket, approve QB-1001 milk, reject QB-1003 kettle, actual evals/results | Planned |
| 8 | Triage/change card/API/frontend/tracing/CI after required work and later permission | Deferred, not current blockers |
| 9.1 | docs/readme PR: truthful features/install/run/tests, guardrails and actual scores | Pending |
| 9.2, No AI | Student checks all PRs merged, fresh clone/install/tests/chat, Done feature docs/evals, no keys/env/venv/logs/real data, GitHub key-prefix search, sheet A-F | Pending |
| 9.3 | Student submits repo/sheet links, merged PRs, test count/scores; lead confirms; latest resubmission counts | Pending |
| After submission | No AI final questions (~45 min); five-minute demo of attacks, approve/reject, summary, tests and rule->test->code | Pending |
| Help pp23-24 | Read troubleshooting, ask lead after ten minutes, pip command equivalents and full pre-merge checklist | Apply throughout |

Current guide/DOCX both use Parts A-F; the older A-G discrepancy note was incorrect/outdated. The marking table says 5 for understanding while the check says 10; lead resolves grading. If a key leaks, revoke/replace it in AI Studio; deleting a file is insufficient.

## 6. Documentation review gate

- [x] All nine feature documents retain template headings; specs say what/why, plans how; no invented completed state.
- [x] Every required S/R/L/G rule maps to a criterion/test/task; 90 feature and 12 setup criteria; R19-R23 and S8 deferred.
- [x] Exact signatures/tools/log format, limits/boundaries, prompt/refusal strings and eval targets checked against sources.
- [x] Review documents against sources/user instructions for contradictions and unsafe interim behavior; findings fixed and recorded in PLANNING-REVIEW.md.
- [x] Verify fixed AGENTS section 13 and supplied kit unchanged; no app/test code, secrets or generated artifacts imported.
- PR publication, exact-head review and conditional merge are recorded in GitHub's PR timeline; do not pre-claim a merge in this pre-merge commit.
- After reporting the merge URL, stop for implementation instruction; old Feature 1 code remains separate.

Record future results in feature task/evidence files and separate answer sheet using actual output. Student-only checks, personal details/reflections and lead review remain pending until supplied.
