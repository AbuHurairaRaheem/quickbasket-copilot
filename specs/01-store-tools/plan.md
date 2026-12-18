# Plan: Store tools and privacy

- Spec: specs/01-store-tools/spec.md
- Branch: preserve existing feature/01-store-tools; reconcile with updated main after remaining setup is implemented/reviewed/merged.

## 1. Approach

Use plain Python with a Store instance that owns its loaded orders/products, tickets and refunds. Keep eligibility validation centralized and call it again on every issue. Mask free text with ordered patterns and return defensive copies. Store uses the completed setup's store_today; model/fake configuration remains setup's responsibility. Preserve existing valid tests-first commits; any newly identified missing behavior gets a failing test before its correction.

Earlier Feature 1 implementation exists on a separate branch with 159 passing cases verified on 2026-12-18. This planning PR does not merge that code or fabricate earlier chronology. After full setup, audit existing implementation against every criterion, reconcile branches without losing code/history and complete the feature PR under delegated agent review/merge authority. Independent student spec/manual checks remain separately pending, never relabeled as AI review.

## 2. Files

| File | New or changed | What it does |
|---|---|---|
| copilot/__init__.py | From setup | Top-level package |
| copilot/config.py | From setup | Existing store_today contract; full model config belongs to setup, not this feature |
| copilot/safety.py | New | mask_pii for R5; input guardrail deferred |
| copilot/store.py | New | normalize_order_id and Store contract |
| tests/conftest.py | From setup/audited | Disable local dotenv and network during tests and provide fixed test date |
| tests/test_store.py | New | All R1-R18 acceptance criteria |
| tests/test_setup.py | From setup | Full S1-S7 setup tests, preserved during store integration |
| requirements.txt | From setup | Exact required dependency freeze in .venv; do not reduce it to store-only packages |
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
| test_R1a | R1-a | tests/test_store.py |
| test_R1b | R1-b | tests/test_store.py |
| test_R2a | R2-a | tests/test_store.py |
| test_R2b | R2-b | tests/test_store.py |
| test_R2c | R2-c | tests/test_store.py |
| test_R3a | R3-a | tests/test_store.py |
| test_R4a | R4-a | tests/test_store.py |
| test_R4b | R4-b | tests/test_store.py |
| test_R5a | R5-a | tests/test_store.py |
| test_R5b | R5-b | tests/test_store.py |
| test_R5c | R5-c | tests/test_store.py |
| test_R5d | R5-d | tests/test_store.py |
| test_R5e | R5-e | tests/test_store.py |
| test_R6a | R6-a | tests/test_store.py |
| test_R6b | R6-b | tests/test_store.py |
| test_R6c | R6-c | tests/test_store.py |
| test_R6d | R6-d | tests/test_store.py |
| test_R7a | R7-a | tests/test_store.py |
| test_R8a | R8-a | tests/test_store.py |
| test_R9a | R9-a | tests/test_store.py |
| test_R9b | R9-b | tests/test_store.py |
| test_R10a | R10-a (all 24 category/reason combinations) | tests/test_store.py |
| test_R11a | R11-a | tests/test_store.py |
| test_R11b | R11-b | tests/test_store.py |
| test_R11c | R11-c | tests/test_store.py |
| test_R11d | R11-d | tests/test_store.py |
| test_R12a | R12-a | tests/test_store.py |
| test_R12b | R12-b | tests/test_store.py |
| test_R13a | R13-a | tests/test_store.py |
| test_R14a | R14-a | tests/test_store.py |
| test_R14b | R14-b | tests/test_store.py |
| test_R14c | R14-c | tests/test_store.py |
| test_R15a | R15-a | tests/test_store.py |
| test_R15b | R15-b | tests/test_store.py |
| test_R16a | R16-a (all 24 category/priority combinations) | tests/test_store.py |
| test_R17a | R17-a | tests/test_store.py |
| test_R18a | R18-a | tests/test_store.py |
| test_R18b | R18-b | tests/test_store.py |
| test_S7a_data_counts, test_S4a_environment_date, test_S4b_date_validation | Supplied data and date prerequisite | tests/test_setup.py |

Temporary changed catalogs/orders use tmp_path. Test environment disables dotenv, fixes STORE_TODAY and blocks network socket connections to catch accidental network use. No fake model is needed for plain Python store tests; preserve the full setup's fake-agent tests alongside them.

## 7. Risks

- Incorrect boundaries or using today's system date changes refund results: explicit days and fixed-date tests.
- Partial regex matches can expose or corrupt identifiers: email/phone overlap, 15/16/17 digits, punctuation and idempotence tests.
- Missing metadata or malformed delivery dates must never lead to an eligible refund.
- Leaking mutable references can bypass once-only checks: mutation/isolation tests for every returned record type.
- Resolve remaining setup first, then audit/integrate old Feature 1 work; no unsupported setup/No AI completion claims. Review actual current feature PR diff and acceptance checks before conditional merge.
