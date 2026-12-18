# Spec: Support chat agent and logs

- Feature: 02 Support chat agent and logs
- Status: Draft
- Planning review is delegated to the agent. Independent student checks and implementation completion are not implied by document approval.

## 1. Goal

Give QuickBasket staff a conversational assistant that uses trustworthy store information, remembers only the current chat and remains usable after a failed action. Keep a traceable diary of activity without storing customers' personal data or secrets.

## 2. User stories

- As a support worker, I want the assistant to look up orders/products and check refund rules rather than invent facts.
- As a support worker, I want follow-up questions to refer to the same conversation and a new chat to forget it.
- As a staff approver, I want every proposed refund shown before it is issued and my decision recorded.
- As a supervisor, I want a readable activity summary and recent events with protected customer information.

## 3. Rules

- R24: Offer exactly the five contracted actions: get_order, find_products, check_refund, issue_refund, create_ticket. Refund issuance requires real staff approval.
- R25: Include supplied store policies; use tools for order facts; check eligibility before promising refunds; reply in English, Urdu or Roman Urdu according to the customer; stay on QuickBasket topics; offer/create a ticket for unresolved support issues.
- R26: Remember the same conversation and isolate different conversations; staff can reset at any time.
- R27: Staff chat in the terminal; show action progress, but display only the final checked customer reply. new resets, exit ends.
- R28: An action error does not crash the chat; apologize, offer a ticket and permit later messages.
- R29: Model and key come from settings, never hardcoded in application behavior.
- L1: Store one machine-readable event per line in one activity file.
- L2: Each event has ISO time, INFO/WARNING/ERROR level, event name and a chat ID when applicable.
- L3: Record message_in, message_out, tool_call and approval at INFO; guardrail_blocked, prompt_leak_blocked and chat_flagged at WARNING; error at ERROR.
- L4: Mask every personal identifier in event text, including nested values; never log the API key; cap message text at 500 characters (blocked input excerpt at 200).
- L5: Each executed tool event includes tool name, masked inputs, success/failure and elapsed milliseconds.
- L6: Record staff approval/rejection and reason. A rejected refund makes no payment.
- L7: Summary returns exactly messages_in, messages_out, tool_calls, tool_errors, blocked, refunds_approved, refunds_rejected and errors using the contracted counting definitions.
- L8: Staff can request the summary and readable last events from the terminal.

G8 is a required cross-feature dependency: the first runnable refund-capable chat must pause for staff approval. Feature 3 completes the full guardrail stack; an unsafe intermediate refund chat is not an acceptable deliverable.

## 4. Acceptance criteria

- R24-a: Given scripted requests, when each of the five actions is selected with its contracted inputs, then the matching store action really runs and the model receives its result; no sixth action exists.
- R24-b: Given a valid refund for QB-1001/F-102, when issuance is requested, then it waits for staff before any refund record exists; the same action resumes only after an actual decision (joint G8).
- R25-a: Given the supplied policies and store date 2026-12-21, when a conversation starts, then the instructions include all policy text and the required behavior: factual tool use, refund checks, customer's language, QuickBasket-only scope and ticket escalation.
- R25-b: Given "Where is my order qb1005?", when supported by an order lookup, then the answer reflects QB-1005's actual out_for_delivery status; no unsupported order fact is invented.
- R25-c: Given "Do you sell LED bulbs?", when products are searched, then the reply uses the matching E-404 product/price/stock result.
- R25-d: Given English, Urdu or Roman Urdu messages, when handled with the configured model, then reply in the customer's language. Offline tests check the required instructions, while real/manual interactions establish actual language behavior.
- R25-e: Given an unrelated cricket-poem request, when answered, then politely return to QuickBasket support without unrelated content or an unnecessary store action; given "The rider was rude", then a complaint ticket is created.
- R26-a: Given QB-1005 was discussed, when the same chat asks "And what was in it?", then earlier messages remain available and the assistant resolves the same order using actual tool data.
- R26-b: Given a different chat ID, when asked the prior order number, then no previous chat history is visible. Two separately built agents do not share state.
- R27-a: Given a terminal conversation, when new is entered, then create a fresh chat ID; exit ends without another model call.
- R27-b: Given a multi-step reply containing unsafe draft text, when progress is shown, then only tool-step labels appear during execution and the final safety-approved reply appears once; unsafe text never appears temporarily.
- R28-a: Given a store action raises an ordinary error, when the agent handles it, then return a useful tool-error result, log failure/error, apologize/offer a ticket, and accept the next customer message. An approval pause is not treated as a tool failure.
- R29-a: Given a fake injected model and environment configured otherwise, when building the agent, then use only the injected model; no provider factory or real network call occurs outside configuration.
- L1-a: Given two recorded events, when reading the log, then there are two independently parseable JSON lines; a missing parent directory is created.
- L2-a: Given any chat event, when recorded, then ISO time, allowed level, exact event name and matching thread_id are present.
- L3-a: Given each of the eight event types, when recorded, then its event name/level match the client table. G-specific event production is verified in Feature 3.
- L3-b: Given one customer turn with a tool call and an approval pause/resume, when completed, then record one message_in, each executed tool once, the actual decision once and one final message_out. Resuming does not invent another customer turn; interrupt payloads are staff progress, not final customer replies.
- L4-a: Given phone/CNIC/email/card values in text, nested dictionaries and lists, when recorded, then none of the complete identifiers survives and the correct labels appear.
- L4-b: Given incoming/outgoing messages of 499, 500 and 501 characters, when logged, then text lengths are 499, 500 and 500 after masking; input chars is the original message length. Given a blocked excerpt of 199, 200 or 201 characters, retain at most 200. Truncate only after masking.
- L4-c: Given a configured dummy secret appearing inside an error or nested field, when recorded, then the secret does not appear anywhere in the serialized event.
- L5-a: Given successful get_order and a failing store action, when executed, then tool_call has tool, masked args, boolean ok and nonnegative numeric ms; the failure also records an error with where/error.
- L6-a: Given staff approval for QB-1001/F-102, when resumed on the same chat, then log approval with tool issue_refund, decision approve and reason and record the eligible 520 refund.
- L6-b: Given staff rejection of QB-1003/E-401 with a reason, when resumed, then log reject/reason, record no refund and politely explain the rejection; both cases integrate with G8.
- L7-a: Given a missing log, when summarized, then return all eight keys as zeros.
- L7-b: Given known mixed events, when summarized, then count incoming/outgoing/tool events, tool ok=false, both block event types, issue_refund approve/auto, issue_refund reject and every ERROR-level event exactly; unrelated approvals are not refunds.
- L8-a: Given summary and at least 21 events, when summary and last 20 are requested, then show the correct summary and the last 20 in source order, readable and still masked; with fewer than 20 show all available events.

## 5. Edge cases

- One action fails while later messages must still work; a pause/resume is not an error.
- A new chat must not inherit history, counters or pending decisions from a previous chat.
- Personal data may be nested, in an exception or near the truncation boundary.
- A pending refund can be rejected without any refund record; resuming must not duplicate logs or payment.
- A missing log yields zero summary rather than a crash or invented activity.

## 6. Not included

- Triage/structured category prediction, API endpoints, browser UI, tracing and CI bonuses.
- Real payments, persistent chat/store-action database, RAG or external messaging.
- G1-G12 completion or real-model scores before Feature 3; do not claim the agent is fully protected merely because approval is present.
- Changes to supplied policies, fixtures, public action names or log formats.

## 7. Questions and client answers

| Question | Client's answer |
|---|---|
| Which actions and inputs are allowed? | Exactly TECH-REQUIREMENTS sections 4-5. |
| Is streaming the final reply allowed? | No; show tool steps and wait for full safety checks, R27. |
| Does memory survive a restart? | Not required; separate in-memory chat IDs are sufficient. |
| Can model text grant approval? | No; real staff must decide, G8. |
| Is there a web app in required scope? | No; terminal chat/log commands are required, frontend is bonus. |

## 8. Change log

- v1 (2026-12-18): complete required R24-R29/L1-L8 planning before further implementation; G8 dependency identified explicitly.
