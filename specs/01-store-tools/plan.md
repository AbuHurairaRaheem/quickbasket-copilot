# Plan: Store tools and privacy

- Spec: specs/01-store-tools/spec.md
- Branch: feature/01-store-tools (based on setup/project until setup is reviewed/merged).

## 1. Approach

Use plain Python with a Store instance that owns its loaded orders/products, tickets and refunds. Keep eligibility validation centralized and call it again on every issue. Mask free text with ordered patterns and return defensive copies. Write tests first, observe missing-code failure and commit before implementation. Add only the store-date portion of config as the necessary setup dependency; full model/fake-model setup remains pending, not silently declared complete.

The user explicitly requested Feature 1 before setup review/merge. Preserve that scope on a separate branch and document the deviation from the normal merged-base workflow. The spec stays Draft until actual student review; no invented No AI review evidence.

## 2. Files

| File | New or changed | What it does |
|---|---|---|
| copilot/__init__.py | New | Top-level package |
| copilot/config.py | New | store_today only; environment/date setup prerequisite, no model yet |
| copilot/safety.py | New | mask_pii for R5; input guardrail deferred |
| copilot/store.py | New | normalize_order_id and Store contract |
| tests/conftest.py | New | Disable local dotenv during tests and provide fixed test date |
| tests/test_store.py | New | All R1-R18 acceptance criteria |
| tests/test_setup.py | New | Data/date prerequisite checks only; full S6/S7 agent setup deferred |
| requirements.txt | New | Exact freeze of the Feature 1 dependencies in .venv |
| specs/01-store-tools/verification.md | New | Actual red/green results and safe guide examples |
| PROJECT-PLAN.md, ANSWER-SHEET.md | Changed | Actual progress and evidence without claiming student completion |

## 3. Data

Read supplied UTF-8 JSON lists without modifying the source. Orders refer to products by SKU. Enrich returned lines with catalog name/category and ordered qty/price/line_total. Store action lists live on each instance. Example refund: {"refund_id":"RF-0001","order_id":"QB-1001","sku":"F-102","reason":"damaged","amount":520}. Monetary values stay integers.

## 4. Functions

| Function | Input | Output | Rules |
|---|---|---|---|
| store_today | none | ISO date text, from .env/environment or supplied project default | S4 prerequisite |
| normalize_order_id | text | canonical ID or None, using a complete ASCII match | R1 |
| mask_pii | text | labels for email, CNIC, card, phone, preserving all other text | R4-R5 |
| Store(data_dir="data", today=None) | folder, optional ISO date | independent instance; None calls store_today | R18, R11 |
| get_order | order_id | defensive enriched order dict or None | R1-R5 |
| find_products | query | defensive list of <=5 product dicts | R6 |
| check_refund | order_id, sku, reason | eligible/amount/message dict, no mutation | R7-R13 |
| issue_refund | order_id, sku, reason | ok/refund_id/amount or ok/error, reusing eligibility rules | R7-R14 |
| create_ticket | summary, category, priority, order_id=None | ok/ticket_id or ok/error | R15-R17 |
| list_tickets, list_refunds | none | deep copies of instance records | R18 |

Privacy replacement order: complete emails, CNICs, cards, phones. Whole-token guards prevent partial redaction of longer identifiers. Do not interpret notes as instructions. Order main phone uses first-four/last-two masking separately from full free-text PII labels.

## 5. Screens

No application screen in this feature. Tests and documented short Python commands demonstrate the six guide calls. Actual student manual checks remain a separate pending checkpoint.

## 6. Test plan

Each acceptance ID maps to the matching test prefix in tests/test_store.py; parametrization checks all documented variants and category combinations.

| Test prefix | Checks criterion | Test file |
|---|---|---|
| test_R1a, test_R1b | R1-a, R1-b | tests/test_store.py |
| test_R2a, test_R2b, test_R2c | R2-a through R2-c | tests/test_store.py |
| test_R3a | R3-a | tests/test_store.py |
| test_R4a, test_R4b | R4-a, R4-b | tests/test_store.py |
| test_R5a through test_R5e | R5-a through R5-e | tests/test_store.py |
| test_R6a through test_R6d | R6-a through R6-d | tests/test_store.py |
| test_R7a | R7-a | tests/test_store.py |
| test_R8a | R8-a | tests/test_store.py |
| test_R9a, test_R9b | R9-a, R9-b | tests/test_store.py |
| test_R10a | R10-a (all 24 category/reason combinations) | tests/test_store.py |
| test_R11a through test_R11d | R11-a through R11-d | tests/test_store.py |
| test_R12a, test_R12b | R12-a, R12-b | tests/test_store.py |
| test_R13a | R13-a | tests/test_store.py |
| test_R14a through test_R14c | R14-a through R14-c | tests/test_store.py |
| test_R15a, test_R15b | R15-a, R15-b | tests/test_store.py |
| test_R16a | R16-a (all 24 category/priority combinations) | tests/test_store.py |
| test_R17a | R17-a | tests/test_store.py |
| test_R18a, test_R18b | R18-a, R18-b | tests/test_store.py |
| test_S7a_data_counts, test_S4a_environment_date, test_S4b_date_validation | Supplied data and date prerequisite | tests/test_setup.py |

Temporary changed catalogs/orders use tmp_path. Test environment disables dotenv, fixes STORE_TODAY and blocks network socket connections to catch accidental network use. No fake model is needed for plain Python store tests; the S6 agent fake belongs to remaining setup work.

## 7. Risks

- Incorrect boundaries or using today's system date changes refund results: explicit days and fixed-date tests.
- Partial regex matches can expose or corrupt identifiers: email/phone overlap, 15/16/17 digits, punctuation and idempotence tests.
- Missing metadata or malformed delivery dates must never lead to an eligible refund.
- Leaking mutable references can bypass once-only checks: mutation/isolation tests for every returned record type.
- Setup is partial: do not claim agent setup tests or a real model check passed. Feature PR remains draft until review and preceding setup are resolved.
