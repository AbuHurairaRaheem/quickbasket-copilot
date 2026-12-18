# Plan: Support chat agent and logs

- Spec: specs/02-agent-logs/spec.md
- Prerequisites: completed setup/fake-agent loop and reviewed/merged Feature 1. Branch: feature/02-agent-logs.

## 1. Approach

Build the injected-model agent with LangChain 1.x create_agent, five typed wrappers over Store and InMemorySaver when checkpointer is None. Centralize system-prompt assembly and include all supplied policies, date and required behaviors. Add JSONL logging and a custom middleware for messages/tool execution with recoverable ordinary errors. Use a small CLI adapter for thread IDs, update streaming and staff decisions. Integrate the required G8 approval path before exposing runnable refund-capable chat; Feature 3 owns full security validation. All tests use tests/fakes.py, never .env/network.

## 2. Files

| File | New or changed | Responsibility |
|---|---|---|
| copilot/agent.py | New | TOOL_NAMES, wrappers, prompt and build_agent; no model constructor |
| copilot/logs.py | New | log_event and summarize_logs exact contract; recursive masking and secret exclusion |
| copilot/cli.py | New | chat, new, exit, tool progress, final reply, approval/resume and logs/--last |
| tests/test_agent.py | New | Injected fake, all wrappers, prompt, memory, errors and CLI integration |
| tests/test_logs.py | New | Serialization, fields, privacy, truncation, event counts and readable CLI |
| tests/test_guardrails.py | New/shared | Early G8 pause/approve/reject regression tests; expanded in Feature 3 |
| tests/fakes.py | Changed if needed | Extend only required scripted behavior; retain setup contract |
| specs/02-agent-logs/verification.md | Later | Actual tests and manual examples, never invented output |

## 3. Data

Each invocation uses configurable.thread_id. Agent/checkpointer state owns messages and pending decisions; stores own action lists. Pass runtime thread ID into middleware rather than global mutable state. One application store can serve successive staff chats, while chat memories stay isolated; evals use a new store per case. Agent construction uses only the model passed in.

Exact tool names/order: ["get_order", "find_products", "check_refund", "issue_refund", "create_ticket"]. Wrappers have docstrings explaining purpose, when to use and all input meanings; serialize store results as text/JSON. get_order unknown returns not found. Inputs remain order_id, query, sku, reason, summary, category, priority and optional order_id as specified; no additional tool exposed.

System prompt contains complete data/policies.md, store date, tool-grounded factual/refund behavior, language matching, QuickBasket-only scope, escalation and the G5 security text as the guardrail integration lands. Prompt text alone does not validate a refund.

Log schema, exactly TECH-REQUIREMENTS section 6:

| Event / level | Extra fields |
|---|---|
| message_in / INFO | text masked max500; chars original length |
| message_out / INFO | text masked max500 |
| tool_call / INFO | tool, args masked recursively, ok bool, ms numeric |
| approval / INFO | tool, decision approve/reject/auto, reason |
| guardrail_blocked / WARNING | rule empty/too_long/jailbreak; text masked max200 |
| prompt_leak_blocked / WARNING | no additional required fields |
| chat_flagged / WARNING | ticket_id |
| error / ERROR | where, error masked and secret-safe |

Every line has time ISO, level, event, and thread_id for chats. log_event creates parent, appends exactly one JSON line and returns its dictionary. Mask all nested text and scrub configured nonempty secrets before truncation/serialization; do not interpolate raw exceptions into terminal/log output. Unit tests use dummy secrets only.

summarize_logs returns exactly messages_in, messages_out, tool_calls, tool_errors, blocked, refunds_approved, refunds_rejected, errors. Count tool_errors from tool_call.ok false; blocked from guardrail_blocked plus prompt_leak_blocked; approved from issue_refund approval decisions approve/auto; rejected from issue_refund reject; errors from all ERROR-level lines. Missing file means eight zeros. G8 interactive/eval flow never uses auto approval; auto is retained only in summary's exact contract.

## 4. Functions

| Function/command | Input | Output | Rules |
|---|---|---|---|
| build_agent(model, store, checkpointer=None, log_path="logs/copilot.jsonl") | Injected objects and optional saver/path | create_agent with five tools, policies, middleware and memory; final form includes G1-G9 | R24-R29, L1-L6 |
| TOOL_NAMES | Fixed names | Exact five-name list | R24 |
| get_order(order_id: str) | Customer order number | JSON/order or not found | R1-R4, R24 |
| find_products(query: str) | Search text | JSON list <=5 | R6, R24 |
| check_refund(order_id: str, sku: str, reason: str) | Refund request | Eligibility text/JSON | R7-R13, R24 |
| issue_refund(order_id: str, sku: str, reason: str) | Staff-approved proposed action | Refund/error JSON | R14, R24, G8 |
| create_ticket(summary: str, category: str, priority: str, order_id=None) | Ticket fields | Ticket/error JSON | R15-R17, R24 |
| log_event(path, event, level="INFO", **fields) | Exact event fields | Written event dict | L1-L6 |
| summarize_logs(path) | Log path | Exact eight counts | L7 |
| python -m copilot.cli chat | Terminal input/decisions | Safe final replies and tool-step labels | R26-R28, G8 |
| python -m copilot.cli logs [--last 20] | Optional recent count | Summary and readable recent lines | L8 |

Logging middleware records one customer input and final output, wraps actual tool execution with a monotonic elapsed timer, logs ok/error and turns ordinary tool exceptions into a correctly correlated safe ToolMessage. Do not catch BaseException or swallow LangGraph interrupts. Log approvals in the CLI decision adapter once before resume on the same thread. No duplicate message_in on resume and no message_out for an approval-pending payload. Blocked final replies integrate with Feature 3 even when no model stream chunk exists.

Early G8 uses built-in HumanInTheLoopMiddleware for issue_refund with approve/reject only and a checkpointer, default batched mode. Display every requested action, collect one decision/reason each in order and resume with the same thread configuration. No edit/respond/auto path substitutes for authorization. Feature 3 tests one and multiple pending actions, rejections and budgets.

## 5. Screens

Terminal chat: customer prompt, "using get_order"-style progress, staff-only approval details and approve/reject with reason, then final checked customer reply. new resets thread_id; exit stops. Logs command shows summary and optionally last20 readable sanitized events. No frontend/API.

## 6. Test plan

Each row is a criterion, even when implemented as a parametrized test. At least eight combined agent/log tests is a floor, not a substitute for this full mapping.

| Criterion | Test name | Test file |
|---|---|---|
| R24-a | test_R24a_exact_five_tools_call_store | tests/test_agent.py |
| R24-b | test_R24b_refund_waits_for_staff | tests/test_guardrails.py |
| R25-a | test_R25a_policies_date_and_behavior_in_prompt | tests/test_agent.py |
| R25-b | test_R25b_order_fact_from_tool | tests/test_agent.py |
| R25-c | test_R25c_product_fact_from_tool | tests/test_agent.py |
| R25-d | test_R25d_language_instruction; actual three-language manual checks | tests/test_agent.py |
| R25-e | test_R25e_scope_and_complaint_escalation | tests/test_agent.py |
| R26-a | test_R26a_same_thread_history | tests/test_agent.py |
| R26-b | test_R26b_different_threads_and_agents_isolated | tests/test_agent.py |
| R27-a | test_R27a_cli_new_and_exit | tests/test_agent.py |
| R27-b | test_R27b_progress_without_unchecked_tokens | tests/test_agent.py |
| R28-a | test_R28a_tool_error_recovery_not_interrupt | tests/test_agent.py |
| R29-a | test_R29a_injected_model_only | tests/test_agent.py |
| L1-a | test_L1a_jsonl_append_and_parent | tests/test_logs.py |
| L2-a | test_L2a_required_fields_and_thread | tests/test_logs.py |
| L3-a | test_L3a_event_levels | tests/test_logs.py |
| L3-b | test_L3b_pause_resume_no_duplicate_events | tests/test_agent.py |
| L4-a | test_L4a_recursive_pii_masking | tests/test_logs.py |
| L4-b | test_L4b_mask_then_truncate_boundaries | tests/test_logs.py |
| L4-c | test_L4c_secret_not_serialized | tests/test_logs.py |
| L5-a | test_L5a_tool_success_failure_timing | tests/test_agent.py |
| L6-a | test_L6a_approval_logged_and_pays | tests/test_guardrails.py |
| L6-b | test_L6b_rejection_logged_and_does_not_pay | tests/test_guardrails.py |
| L7-a | test_L7a_missing_log_zero_summary | tests/test_logs.py |
| L7-b | test_L7b_exact_summary_counts | tests/test_logs.py |
| L8-a | test_L8a_summary_last20_and_short_log | tests/test_logs.py |

Scripted fake responses prove plumbing/tool routing, not real-model language fidelity or attack resistance. Those get manual/eval evidence. Use tmp_path for every log; deliberately failing test tools are fictional and do not perform payments/network.

## 7. Risks

- Pauses/resumes can duplicate message events; explicit count assertions cover this.
- Exception recovery can swallow interrupts; test ordinary exceptions and real approval interruption separately.
- Logging before masking/truncation can leak PII/secrets; inspect serialized lines and terminal capture.
- Transcript replay is not proof of model reasoning; check actual tool execution/history and reserve real behavior for manual checks/evals.
- Full middleware ordering and all limits are finalized/tested in Feature 3; no interim refund bypass is allowed.
- API versions may differ from examples: inspect installed official docs before implementation and ask if source requirements cannot be met.
