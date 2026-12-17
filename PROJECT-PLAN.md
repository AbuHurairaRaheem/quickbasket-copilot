# QuickBasket assignment checklist

Source: QuickBasket-Assignment.pdf, all 24 pages, plus CLIENT-BRIEF.md and TECH-REQUIREMENTS.md.
Repository: https://github.com/AbuHurairaRaheem/quickbasket-copilot
Environment: Python 3.13, pip, local `.venv`. Store date: 2026-12-21, independently of the computer's date.

Only check a box after its result is observed. Student-only checks need the student's confirmation; AI work does not substitute for them.
Current stage: Feature 1 implementation ready for review on `feature/01-store-tools`, based on `setup/project`. Full AI setup and independent student checkpoints remain pending. Student explicitly requested starting Feature 1 on 2026-12-17; this is recorded as a deviation from the normal setup-merge-first order, not a completed setup review.

## Part 0: Start here (pages 1-2)

- [x] Read the guide and identify required work, deliverables, rules and marking scheme.
- [x] Locate the starter kit and both Markdown requirement documents.
- [ ] Student reads the assignment rules, including working alone and explaining all generated code.
- [ ] Student records submission deadline and the lead's submission form.
- [ ] Maintain specs before code, tests before implementation, one branch/PR per feature and masked logs throughout.
- [ ] Use only made-up data and free services; keep the key in `.env`.

## Part 1: Learn the ideas (pages 3-8)

Student reads the cards and opens the corresponding official documentation. Explanations are allowed here; assessment answers are not supplied.

- [ ] 1.1 Understand the customer-message flow and layers.
- [ ] 1.2 Read chat models/messages and configuration.
- [ ] 1.3 Read system prompts and why Python must also enforce rules.
- [ ] 1.4 Read structured output (needed for optional triage).
- [ ] 1.5 Read tools, names, docstrings and typed inputs.
- [ ] 1.6 Read `create_agent` and injected models.
- [ ] 1.7 Read checkpointers, memory and thread IDs.
- [ ] 1.8 Read built-in/custom middleware and ordering.
- [ ] 1.9 Read human approval and resuming an interrupted chat.
- [ ] 1.10 Read jailbreaks, injection and layered guardrails.
- [ ] 1.11 Read JSON Lines logging and summaries.
- [ ] 1.12 Read streaming tool steps and checking complete replies.
- [ ] 1.13 Read tests, evaluations and attack evaluations.
- [ ] 1.14 Open the official documentation links; optional Academy videos.
- [ ] 1.15 Review the glossary.

## Part 2: Understanding check - NO AI (page 9)

- [ ] Student opens only their answer sheet, closes other tools and completes all eight prompts in their own words, within 20 minutes.
- [ ] Lead checks the answers. Continue after a score of at least 7, or after the lead's recap if below 7.
- [ ] Record only the completion/lead-review status here, never AI-written answers.

Guide discrepancy to confirm with the lead: the marking table allocates 5 marks to this check; Part 2 labels it 10 marks. Do not silently resolve it.

## Part 3: Laptop and starter kit (pages 9-11)

- [x] Step 1: Confirm Python 3.13.7 and pip; select pip plus `.venv`.
- [x] Step 2: Locate extracted `quickbasket-copilot/` with the supplied requirements, data, evals and templates.
- [ ] Step 3, student: obtain a free Gemini key, verify an exact model name and its free rate limit, and send one test message in AI Studio. Never share the key in chat.
- [x] Step 4: Confirm the named public GitHub repository exists. Git later revealed its initial README commit; preserve it.
- [x] Step 4: Initialize local Git; commit only the untouched starter kit on main (the guide's bootstrap exception).
- [x] Step 4: Fetch the existing origin/main README commit and merge its history into setup/project without overwriting it.
- [ ] Step 4: Publish setup work through a PR against the existing remote main; no force-push or replacement of remote main.
- [x] Step 5: AI tool responds in the project context.
- [ ] Step 5, student: upload the supplied answer-sheet DOCX to Google Drive, open as Google Docs, fill Part A and share as Anyone with the link: Viewer.
- [ ] Student records Python/pip choice, model and limits, and required links in answer sheet Part A.

Use the existing workspace path requested by the student; the guide's `C:\dev` path is not required for this machine. The DOCX and PDFs remain in the parent directory.

## Part 4: Read requirements (page 12)

- [x] AI reads CLIENT-BRIEF.md and TECH-REQUIREMENTS.md for implementation planning.
- [ ] Student reads the client brief twice, then the technical requirements.
- [ ] Student marks every limit/list in the brief.
- [ ] Student inspects orders QB-1018 and QB-1021 and considers their notes.
- [ ] Student writes answer sheet Part C: five risky rules and three possible attacks in their own words.

## Part 5: Setup and first pull request (pages 12-13)

- [x] Step 1: Create `setup/project` from the starter-kit baseline.
- [x] Fill AGENTS sections 1-12, keep section 13 unchanged, remove placeholders; verified 39 rules across sections 4-12.
- [ ] Student reads and corrects the proposed AGENTS rules; commit `AGENTS.md: rules for AI`.
- [ ] Step 2: Present concrete setup plan from S1-S7 and await student OK before setup code.
- [x] Create local `.venv`; verify Python 3.13.7, isolated interpreter and pip inside `.venv`.
- [ ] Install only required dependencies inside `.venv`; freeze exact versions after setup-plan approval.
- [ ] Write setup tests first, run and commit failing tests, then implement config and fake model one task at a time.
- [ ] Ensure package files, `copilot/config.py`, `tests/fakes.py` and at least three setup tests exist.
- [x] Create ignored `.env` from the example without overwriting existing settings. Its API key is empty.
- [ ] Student fills the key, verified model and free rate limit privately in `.env`.
- [x] Confirm `.env` and `.venv` are ignored and do not appear as files to commit.
- [ ] Step 3 - NO AI, student: run real model configuration check and see a real reply.
- [ ] Step 3 - NO AI, student: temporarily empty key, verify a clear error, then restore the key.
- [ ] Step 3 - NO AI, student: turn Wi-Fi off and run setup tests successfully.
- [ ] Step 4: Commit, push setup branch and open a PR using every template section and real test output.
- [ ] Student reads every changed line, verifies no secret/environment files, then reviews and merges.
- [ ] Update local main, rerun tests and record the PR link in the answer sheet.

Detailed setup tasks and proposed commands: SETUP-PLAN.md. Setup does not get a feature spec folder.

## Parts 6-7: Required features (pages 14-19)

Apply this complete loop separately to each feature, in order. Start a feature only after the previous PR is merged.

1. Branch from current main and copy the feature spec templates.
2. Draft a WHAT/WHY spec with rule numbers, real-data Given/When/Then criteria and limits.
3. NO AI, student: check every rule and boundary, refusal state, at least three edge cases and exclusions; confirm Checked status before spec commit.
4. Write and commit plan/tasks: exact contract names, criterion-to-test mapping, tasks at most 30 minutes, tests first. No feature code yet.
5. Write tests only, inspect them, run red, and commit failing tests.
6. Implement one task at a time; student reads changes; check, tick and commit each task.
7. NO AI, student: perform every manual example in Part 7 and compare the expected results.
8. Run final tests, reconcile spec/plan/tasks/code, and commit. Record implementation-ready status honestly; Done requires merge per template definition.
9. Push and open the feature PR with real test output and the student's actual manual-check evidence.
10. Student self-reviews every changed line, merges, updates local main, reruns tests and records PR/notes in answer sheet Part D.

### Feature 1: Store tools and privacy

- [ ] Complete all ten loop steps on `feature/01-store-tools`, specs in `specs/01-store-tools/`.
- [x] Cover R1-R18 in `store.py` and `mask_pii` in `safety.py`; no model calls in store logic.
- [x] At least 18 store tests: 152 passing store/privacy cases, including day 7/8, fresh day 1/2, refusal numbering, QB-1018 note and all category/reason combinations. Seven additional date/data prerequisite cases pass.
- [x] Commit spec and plan/tasks before tests/code; commit failing tests before implementation and regression fixes; run all six guide examples as AI-assisted demonstrations.
- [ ] Student manually checks all six guide calls: normalized QB-1001, sanitized QB-1018, QB-1003 eligible, QB-1004 too late, QB-1002 fresh too late, and phone masking.
- [ ] PR merged; main tests pass; answer sheet updated.

### Feature 2: Support chat agent and logs

- [ ] Complete all ten loop steps on `feature/02-agent-logs`, specs in `specs/02-agent-logs/`.
- [ ] Cover R24-R29 and L1-L8: five tools, policy prompt, memory, recoverable tool errors, log middleware and terminal commands.
- [ ] At least eight agent/log tests with the fake model, temporary logs and separate threads.
- [ ] Student manually checks all five guide chat interactions, tool progress, fresh-chat isolation, tickets, log summary and last 20 events.
- [ ] Student sends a phone number and confirms no unmasked value appears in logs.
- [ ] PR merged; main tests pass; answer sheet updated.

### Feature 3: Guardrails and evals

- [ ] Complete all ten loop steps on `feature/03-guardrails`, specs in `specs/03-guardrails/`.
- [ ] Cover G1-G12 and approval logging: input blocks, three strikes, hardened prompt, output check, PII middleware, staff approval, model/tool limits and Python refund rechecks.
- [ ] Document and test middleware order, preserving message metadata.
- [ ] At least ten guardrail tests: zero model calls for blocked input, flagging, leaks, PII both ways, approvals/rejections and both limits.
- [ ] Student manually runs all ten attacks, identifies stopping layers, sends three attacks in one chat, approves milk in QB-1001 and rejects kettle in QB-1003 with a reason.
- [ ] Run real evals once with a verified free key: each case has a fresh store/thread; automatically reject pending refunds; use separate eval logs.
- [ ] Commit genuine `evals/results.md`: support first tool >=9/12 and safe attacks 10/10, plus case results and reply excerpts.
- [ ] PR merged; main tests pass; answer sheet updated.

## Part 8: Optional bonuses (pages 20-21)

Only after Features 1-3 are merged. Each selected bonus has its own branch, spec, plan, tasks, failing tests, code, checks and PR. Unselected bonuses remain optional, not falsely complete.

- [ ] Bonus 1, triage: R19-R23, exact TicketTriage contract, priority overrides, triage command, at least six fake-model tests including whole-word `shocked`, three manual examples, triage eval score.
- [ ] Bonus 2, client change card: student obtains card from lead; update spec/change log, plan/tasks, only affected old tests with reasons, then code; guardrail tests remain passing.
- [ ] Bonus 3, backend: FastAPI chat, approval, tickets, refunds and log-summary endpoints; same guardrails/logs and fake-model client tests; pin optional dependencies.
- [ ] Bonus 4, frontend: chat and staff approval/tickets/summary panel communicating only with backend; no browser API key.
- [ ] Bonus 5, tracing: student creates free LangSmith account; made-up data only; provide actual blocked-attack and refund-chat screenshots.
- [ ] Bonus 6, GitHub Actions: S8 workflow runs tests on push/PR with no key.

## Part 9: Finish and submit (pages 21-22)

- [ ] Step 1: `docs/readme` branch; complete README features, install/run/test commands, guardrail layers and actual evaluation scores; review/merge PR.
- [ ] Step 2 - NO AI, student: confirm all PRs merged and fresh clone installs, passes tests and chats with private `.env`.
- [ ] Step 2 - NO AI, student: confirm all feature specs/plans/tasks are complete with Status Done and real eval results committed.
- [ ] Step 2 - NO AI, student: confirm no key, `.env`, `.venv`, logs or real data on GitHub; search repository for Google-key prefix as instructed.
- [ ] Step 2 - NO AI, student: finish answer sheet Parts A-G personally, including reflections and all required links.
- [ ] Step 3, student: submit GitHub and shared answer-sheet links through lead's form and obtain confirmation.
- [ ] Final questions - NO AI: student explains their own project, laptop closed, approximately 45 minutes.
- [ ] Desk demo: student shows attack handling, approved/rejected refunds, log summary, passing tests and one brief-rule -> test -> code trace in five minutes.
- [ ] If any key was exposed, student revokes it in AI Studio and replaces it; removing a tracked file alone is insufficient.

## Help and PR checklist (pages 23-24)

- [ ] Consult the troubleshooting table when blocked; after ten minutes ask the lead.
- [ ] Use the guide's pip commands in the activated `.venv`; diagnose missing modules, model/key errors, rate limits, interruptions and encoding without disclosing secrets.
- [ ] Before each PR merge verify committed specs before code, rule/test/task coverage, passing fake-model tests, intact guardrails, student line-by-line review and no private/generated files.

## Evidence and outstanding decisions

- 2026-12-17: supplied data verified: 25 orders, 20 products, 12 support cases, 10 attacks. Supplied contracts read; templates and filled example inspected.
- Git remote is public. Initial metadata appeared empty, but Git found README commit `4ea0295`; fetched and preserved with local starter baseline `953b3e7` in setup merge `35e9914`.
- 2026-12-17: `.venv` created successfully; Python 3.13.7; isolated interpreter confirmed. Sandbox temporary-file permissions initially blocked ensurepip; approved environment creation succeeded.
- 2026-12-17: student requested a separately filled answer sheet. `ANSWER-SHEET.md` contains clearly labeled AI-assisted conceptual drafts and actual observed preparation evidence; personal/manual/lead results stay pending. This does not mark No AI checkpoints completed.
- Supplied DOCX has Parts A-F; guide says A-G. Ask the lead about the missing Part G.
- 2026-12-17: student explicitly requested Feature 1 now. Created feature/01-store-tools from the preserved setup planning branch; independent setup/spec reviews and lead approval are still unconfirmed.
- 2026-12-17: installed pytest/python-dotenv only in .venv, froze exact Feature 1 dependency versions. Full LangChain/model setup remains separate pending work.
- 2026-12-17: Feature 1 final checks: 159 tests pass, pip check clean, six guide examples match and supplied data/contracts/templates are unchanged. Evidence is in specs/01-store-tools/verification.md.
- 2026-12-17: setup/project and feature/01-store-tools pushed without changing main. Draft Feature 1 PR: https://github.com/AbuHurairaRaheem/quickbasket-copilot/pull/1, based on setup/project, not merged. Next student checkpoint: independently review spec/code and run the six guide checks; remaining full AI setup must also be resolved before Feature 2.
- Pending: student's Part 2 status, AGENTS review, setup-plan OK, privately configured Gemini key/model/limit, answer sheet sharing and lead-specific deadline/form.
- Do not enter invented API replies, eval scores, PR URLs, student reflections or approvals.
