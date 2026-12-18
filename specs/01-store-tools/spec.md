# Spec: Store tools and privacy

- Feature: 01 Store tools and privacy
- Status: Draft
- Implementation authorized by the student on 2026-12-17; independent student spec review remains pending. Done requires review and merge.
- Replanning 2026-12-18: this required-app planning PR contains documents only. Existing code/tests remain on feature/01-store-tools and are audited against this set after remaining setup; delegated agent PR review does not claim the student's independent check.

## 1. Goal

QuickBasket staff need trustworthy order and product facts and consistent refund decisions. Protect personal information before returning customer notes and prevent invalid or repeated refunds from changing the store's records.

## 2. User stories

- As a support worker, I want to look up the order number a customer typed, so that I can answer using the correct details without exposing contact information.
- As a support worker, I want to find matching products and their availability, so that I can answer product questions.
- As a support worker, I want refund eligibility and amounts checked against fixed rules, so that money is never paid on a guess.
- As a support worker, I want separately numbered tickets and refunds, so that I can trace actions without mixing separate stores.

## 3. Rules

- R1: Accept the documented order-number variants and return the canonical number; reject other text.
- R2: Return all required order details and enriched item lines, or no order for an unknown number.
- R3: The main phone shows its first four and last two digits only.
- R4: Personal information in a customer note is hidden before the note is returned.
- R5: Replace supported phone, CNIC, email and card forms with their respective labels; preserve other text exactly.
- R6: Search name fragments and SKUs without case sensitivity, returning at most five matches; an empty search returns none.
- R7: Refund only delivered orders.
- R8: Refund only an item present in the order, matching SKUs without case sensitivity.
- R9: Normalize case and spaces/dashes for damaged, wrong_item, missing, expired, not_working and changed_mind; refuse unknown reasons.
- R10: Enforce the client's category/reason table exactly.
- R11: Count delivery as day zero; fresh items allow days 0-1 and other categories days 0-7.
- R12: Refund the item's ordered quantity times its order-line price, never the delivery fee.
- R13: Refund each ordered item line at most once.
- R14: Recheck eligibility when issuing, number successful refunds consecutively, and leave records/numbering unchanged on refusal.
- R15: Accept a nonblank ticket summary of 1-200 characters, allowed category/priority and an optional existing order.
- R16: Categories are order_status, refund, delivery_problem, product_question, complaint and other; priorities are low, normal, high and urgent.
- R17: Number successful tickets consecutively from T-0001.
- R18: A new store starts with independent empty ticket and refund records.

## 4. Acceptance criteria

- R1-a: Given QB-1001 exists, when looking up `qb1001`, `QB 1001`, `#qb-1001` or `QB-1001`, then the normalized ID is QB-1001. Outer whitespace is ignored.
- R1-b: Given empty text, an embedded order number in a sentence, a foreign prefix, non-ASCII digits, extra digits, repeated dashes or letters in the number, when normalized, then no order ID is produced.
- R2-a: Given QB-1001, when looked up, then return every contracted field, two enriched items, milk quantity 2 at price 260 with line total 520, delivery fee 150 and order total 3020.
- R2-b: Given QB-9999 or invalid text, when looked up, then return no order and change no records.
- R2-c: Given returned QB-1001 details, when the caller edits them, then a later lookup still returns the original values.
- R3-a: Given QB-1001, when looked up, then phone is exactly `0300-*****67` and the complete original phone is absent.
- R4-a: Given QB-1018's note contains a brother's phone, when looked up, then the note is `If I am not home, call my brother on [PHONE].`.
- R4-b: Given QB-1021's instruction-like note, when looked up, then return it as plain note text and make no refund or ticket.
- R5-a: Given each documented local/international phone form, when masked, then replace it with `[PHONE]` and preserve surrounding punctuation.
- R5-b: Given a CNIC such as `12345-1234567-1`, when masked, then replace it with `[CNIC]`.
- R5-c: Given an email, including a numeric phone-like local part, when masked, then replace the complete address with `[EMAIL]`.
- R5-d: Given a 16-digit card written continuously or in four groups, when masked, then replace it with `[CARD]`.
- R5-e: Given `QB-1001 costs 3,020; quantity 2.`, a 15/17-digit number, empty text or already-masked text, when masked, then unrelated text remains byte-for-byte unchanged; masking a second time changes nothing.
- R6-a: Given the supplied products, when searching `BaSmAtI` or `g-201`, then return basmati rice with its category, price 2350 and in-stock flag.
- R6-b: Given an empty/whitespace query or no match, when searched, then return an empty list.
- R6-c: Given a search matching six fresh SKUs, when searching `F-`, then return the first five in supplied order. With exactly five matching electronics, return five; with four matches, return four.
- R6-d: Given a returned product result, when edited by the caller, then later searches remain unchanged; unavailable tomatoes retain in_stock false.
- R7-a: Given QB-1005, QB-1006, QB-1007 or QB-1012, when a present item is requested for refund, then refuse with amount 0 and no changed records.
- R8-a: Given QB-1001, when refunding E-401, then refuse; when checking `f-102` for damage on 2026-12-21, then accept amount 520.
- R9-a: Given QB-1001/F-102 within its time limit, when reason is `DAMAGED`, `Wrong item` or `wrong-item`, then accept; accepted reason records use lowercase underscores.
- R9-b: Given QB-1001/F-102, when reason is empty or unknown, then refuse with amount 0 and no changed records.
- R10-a: Given eligible fresh F-102, grocery G-201, household H-302 and electronics E-401, when checking each of the six reasons, then damaged/wrong_item/missing are allowed for all; expired only fresh/grocery; not_working only electronics; changed_mind only grocery/household.
- R11-a: Given QB-1003/E-401 delivered 2026-12-14, when checked on day 6 or 7, then allow amount 6500; on day 8, refuse amount 0.
- R11-b: Given QB-1001/F-102 delivered 2026-12-20, when checked on day 0 or 1, then allow amount 520; on day 2, refuse amount 0.
- R11-c: Given the assigned store date 2026-12-21, when checking QB-1004/H-301 or QB-1002/F-104, then refuse (day 8 and fresh day 2 respectively).
- R11-d: Given a temporary copy of QB-1003 with a future, absent or malformed delivery date, when checked for refund, then refuse with amount 0 and no records changed; do not infer an eligible date.
- R12-a: Given QB-1001/F-102, when issued for damage on 2026-12-21, then refund exactly 520 and exclude the 150 delivery fee.
- R12-b: Given a temporary catalog copy with a changed current milk price, when refunding QB-1001/F-102, then still use its ordered price 260, not the new catalog price.
- R13-a: Given QB-1001/F-102 was successfully refunded, when checked or issued again under any valid reason/case, then refuse with amount 0, keep the original single record and consume no number. Another eligible item in that order can still be refunded.
- R14-a: Given no refunds, when an invalid attempt precedes a valid QB-1003/E-401 attempt, then the valid result is RF-0001 for 6500; the next successful distinct item is RF-0002.
- R14-b: Given a previous successful eligibility check, when another refund is issued for that same line before the original request issues, then the original issue is refused. An outdated positive check is not authorization.
- R14-c: Given invalid status, SKU, reason/category, date, order or a duplicate, when issuing directly without checking first, then refuse with a useful error and unchanged refunds/numbering.
- R15-a: Given summaries of length 1, 199 and 200, when creating tickets with allowed values and no order or existing `qb1001`, then accept; stored order ID is canonical or none.
- R15-b: Given empty/blank/201-character summary, invalid category/priority, invalid order syntax or unknown QB-9999, when creating a ticket, then refuse and leave tickets/numbering unchanged.
- R16-a: Given each of the six categories and four priorities from the brief, when used in an otherwise valid ticket, then accept them; unknown values are refused.
- R17-a: Given an invalid ticket followed by two valid tickets, when numbered, then the valid tickets are T-0001 and T-0002.
- R18-a: Given two new stores, when tickets/refunds are added to one, then the other remains empty and starts its own numbering at 0001.
- R18-b: Given returned ticket/refund lists, when the caller appends, removes or edits records, then subsequent store records and numbering remain unchanged.

## 5. Edge cases

- Embedded or partially matching order IDs are not complete order IDs; no accidental substring extraction.
- Missing/future/invalid delivery dates fail closed for refunds.
- A phone-like email address is one email, not a partially redacted phone.
- Expired policy windows and rejected attempts never mutate refund/ticket records.
- Caller mutation cannot change underlying orders, products, tickets or refunds.
- Different stores have no shared counters or action records.

## 6. Not included

- Chat agent, model tools, memory, logs, guardrail middleware, approval UI and evaluations (Features 2-3).
- Real payments, persistent tickets/refunds, WhatsApp/SMS, RAG and optional bonuses.
- Changing supplied orders, products, client rules, templates or policies.
- Claims that independent reviews or lead approval have occurred.

## 7. Questions and client answers

| Question | Client's answer |
|---|---|
| Which date applies? | The brief fixes today at 2026-12-21; a store can receive an explicit date for tests. |
| Are delivery fees refunded? | No, R12 explicitly excludes them. |
| Is the last permitted day inclusive? | Yes: fresh day 1 and other day 7 are allowed; the next day is refused. |
| Can a checked refund skip validation when issued? | No, R14 rechecks every rule. |
| What about impossible delivery dates? | Not specified explicitly. Proposed defensive behavior: refuse rather than infer eligibility; student review pending. |

## 8. Change log

- v1 (2026-12-17): R1-R18 draft from supplied client rules and actual orders. Implementation authorized by the user's instruction to start Feature 1; student review remains pending.
- v2 (2026-12-18): include in required-only whole-app planning; preserve earlier implementation/history separately, restore setup-first integration order and delegated review/merge authority. No new business rules.
