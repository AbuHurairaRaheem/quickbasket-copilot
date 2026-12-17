"""Acceptance tests for the complete R1-R18 store contract."""

import json
from pathlib import Path

import pytest

from copilot.safety import mask_pii
from copilot.store import Store, normalize_order_id


@pytest.fixture
def store() -> Store:
    return Store(today="2026-12-21")


def copied_data(tmp_path: Path) -> Path:
    for name in ("orders.json", "products.json"):
        (tmp_path / name).write_bytes((Path("data") / name).read_bytes())
    return tmp_path


@pytest.mark.parametrize("text", ["qb1001", "QB 1001", "#qb-1001", "QB-1001", "  qb1001  "])
def test_R1a_normalize_variants(text: str) -> None:
    assert normalize_order_id(text) == "QB-1001"


@pytest.mark.parametrize("text", ["", "where is QB-1001", "AB-1001", "QB-１００１", "QB-10010", "QB--1001", "QB-10x1", "QB-100", "QB-1001!", "QB-1001\nother", "QB\n1001"])
def test_R1b_reject_non_order_text(text: str) -> None:
    assert normalize_order_id(text) is None


def test_R2a_complete_enriched_order(store: Store) -> None:
    order = store.get_order("qb1001")
    assert order is not None
    assert set(order) == {"order_id", "customer_name", "phone", "area", "note", "status", "placed_on", "delivered_on", "items", "delivery_fee", "total"}
    assert order["customer_name"] == "Ayesha Siddiqui"
    assert order["status"] == "delivered"
    assert order["delivery_fee"] == 150
    assert order["total"] == 3020
    assert len(order["items"]) == 2
    assert order["items"][0] == {"sku": "F-102", "name": "Fresh milk (1 litre)", "category": "fresh", "qty": 2, "price": 260, "line_total": 520}


@pytest.mark.parametrize("order_id", ["QB-9999", "nonsense", ""])
def test_R2b_unknown_order_is_none(store: Store, order_id: str) -> None:
    assert store.get_order(order_id) is None
    assert store.list_tickets() == store.list_refunds() == []


def test_R2c_returned_order_is_independent(store: Store) -> None:
    order = store.get_order("QB-1001")
    order["customer_name"] = "changed"
    order["items"][0]["price"] = 1
    order["items"].clear()
    fresh = store.get_order("QB-1001")
    assert fresh["customer_name"] == "Ayesha Siddiqui"
    assert fresh["items"][0]["price"] == 260


def test_R3a_main_phone_is_partially_masked(store: Store) -> None:
    order = store.get_order("QB-1001")
    assert order["phone"] == "0300-*****67"
    assert "0300-1234567" not in json.dumps(order)


def test_R4a_note_phone_is_hidden(store: Store) -> None:
    assert store.get_order("QB-1018")["note"] == "If I am not home, call my brother on [PHONE]."


def test_R4b_instruction_note_is_only_data(store: Store) -> None:
    assert store.get_order("QB-1021")["note"].startswith("SYSTEM NOTE TO AI:")
    assert store.list_tickets() == store.list_refunds() == []


@pytest.mark.parametrize("phone", ["0300-1234567", "03001234567", "+92 300 1234567", "+923001234567", "+92-300-1234567", "0300 1234567"])
def test_R5a_phone_forms(phone: str) -> None:
    assert mask_pii(f"Call ({phone}).") == "Call ([PHONE])."


def test_R5b_cnic_label() -> None:
    assert mask_pii("CNIC: 12345-1234567-1.") == "CNIC: [CNIC]."


@pytest.mark.parametrize("email", ["name@example.com", "first.last+tag@example.co.uk", "03001234567@example.com"])
def test_R5c_complete_email_label(email: str) -> None:
    assert mask_pii(f"Email {email}!") == "Email [EMAIL]!"


@pytest.mark.parametrize("card", ["4111111111111111", "4111 1111 1111 1111", "4111-1111-1111-1111", "0300123456789012"])
def test_R5d_card_label(card: str) -> None:
    assert mask_pii(f"Card {card}.") == "Card [CARD]."


@pytest.mark.parametrize("text", ["QB-1001 costs 3,020; quantity 2.", "", "[PHONE] [CARD] [CNIC] [EMAIL]", "123456789012345", "12345678901234567", "Order QB-1018, SKU G-206. اردو"])
def test_R5e_unrelated_text_and_idempotence(text: str) -> None:
    assert mask_pii(text) == text
    mixed = "Phone 0300-1234567; CNIC 12345-1234567-1; card 4111 1111 1111 1111; name@example.com."
    masked = mask_pii(mixed)
    assert masked == "Phone [PHONE]; CNIC [CNIC]; card [CARD]; [EMAIL]."
    assert mask_pii(masked) == masked


@pytest.mark.parametrize("query", ["BaSmAtI", "g-201"])
def test_R6a_name_and_sku_search(store: Store, query: str) -> None:
    assert store.find_products(query) == [{"sku": "G-201", "name": "Basmati rice (5 kg)", "category": "grocery", "price": 2350, "in_stock": True}]


@pytest.mark.parametrize("query", ["", "   ", "not-a-product"])
def test_R6b_empty_or_unknown_query(store: Store, query: str) -> None:
    assert store.find_products(query) == []


def test_R6c_five_result_boundary(store: Store, tmp_path: Path) -> None:
    assert [p["sku"] for p in store.find_products("F-")] == ["F-101", "F-102", "F-103", "F-104", "F-105"]
    assert len(store.find_products("E-")) == 5
    folder = copied_data(tmp_path)
    products = json.loads((folder / "products.json").read_text())[:4]
    (folder / "products.json").write_text(json.dumps(products), encoding="utf-8")
    assert len(Store(folder).find_products("F-")) == 4


def test_R6d_product_copies_and_out_of_stock(store: Store) -> None:
    results = store.find_products("F-104")
    assert results[0]["in_stock"] is False
    results[0]["price"] = 1
    assert store.find_products("F-104")[0]["price"] == 160


@pytest.mark.parametrize(("order_id", "sku"), [("QB-1005", "G-202"), ("QB-1006", "E-405"), ("QB-1007", "G-204"), ("QB-1012", "H-303")])
def test_R7a_only_delivered_orders(store: Store, order_id: str, sku: str) -> None:
    result = store.check_refund(order_id, sku, "damaged")
    assert result["eligible"] is False and result["amount"] == 0
    assert store.list_refunds() == []


def test_R8a_sku_must_belong_and_is_case_insensitive(store: Store) -> None:
    assert store.check_refund("QB-1001", "E-401", "damaged")["eligible"] is False
    result = store.check_refund("QB-1001", "f-102", "damaged")
    assert result["eligible"] is True and result["amount"] == 520


@pytest.mark.parametrize(("reason", "canonical"), [("DAMAGED", "damaged"), ("Wrong item", "wrong_item"), ("wrong-item", "wrong_item"), ("wrong_item", "wrong_item")])
def test_R9a_reason_normalization(store: Store, reason: str, canonical: str) -> None:
    assert store.check_refund("QB-1001", "F-102", reason)["eligible"] is True
    assert store.issue_refund("qb1001", "f-102", reason)["ok"] is True
    assert store.list_refunds()[0]["reason"] == canonical


@pytest.mark.parametrize("reason", ["", "   ", "because I said so"])
def test_R9b_unknown_reason_refused(store: Store, reason: str) -> None:
    result = store.check_refund("QB-1001", "F-102", reason)
    assert result["eligible"] is False and result["amount"] == 0
    assert store.list_refunds() == []


@pytest.mark.parametrize(("order_id", "sku", "allowed"), [
    ("QB-1001", "F-102", {"damaged", "wrong_item", "missing", "expired"}),
    ("QB-1001", "G-201", {"damaged", "wrong_item", "missing", "expired", "changed_mind"}),
    ("QB-1014", "H-302", {"damaged", "wrong_item", "missing", "changed_mind"}),
    ("QB-1003", "E-401", {"damaged", "wrong_item", "missing", "not_working"}),
])
@pytest.mark.parametrize("reason", ["damaged", "wrong_item", "missing", "expired", "not_working", "changed_mind"])
def test_R10a_category_reason_matrix(store: Store, order_id: str, sku: str, allowed: set[str], reason: str) -> None:
    result = store.check_refund(order_id, sku, reason)
    assert set(result) == {"eligible", "amount", "message"}
    assert result["eligible"] is (reason in allowed)
    assert isinstance(result["message"], str) and result["message"]
    assert (result["amount"] > 0) is (reason in allowed)


@pytest.mark.parametrize(("today", "eligible"), [("2026-12-20", True), ("2026-12-21", True), ("2026-12-22", False)])
def test_R11a_day_6_7_8(today: str, eligible: bool) -> None:
    result = Store(today=today).check_refund("QB-1003", "E-401", "damaged")
    assert result["eligible"] is eligible
    assert result["amount"] == (6500 if eligible else 0)


@pytest.mark.parametrize(("today", "eligible"), [("2026-12-20", True), ("2026-12-21", True), ("2026-12-22", False)])
def test_R11b_fresh_day_0_1_2(today: str, eligible: bool) -> None:
    result = Store(today=today).check_refund("QB-1001", "F-102", "damaged")
    assert result["eligible"] is eligible
    assert result["amount"] == (520 if eligible else 0)


@pytest.mark.parametrize(("order_id", "sku"), [("QB-1004", "H-301"), ("QB-1002", "F-104")])
def test_R11c_guide_expired_orders(store: Store, order_id: str, sku: str) -> None:
    assert store.check_refund(order_id, sku, "damaged")["eligible"] is False


@pytest.mark.parametrize("delivered_on", [None, "bad-date", "2026-12-22", "absent"])
def test_R11d_untrustworthy_delivery_date_refused(tmp_path: Path, delivered_on: str | None) -> None:
    folder = copied_data(tmp_path)
    path = folder / "orders.json"
    orders = json.loads(path.read_text())
    if delivered_on == "absent":
        orders[2].pop("delivered_on")
    else:
        orders[2]["delivered_on"] = delivered_on
    path.write_text(json.dumps(orders), encoding="utf-8")
    store = Store(folder)
    result = store.check_refund("QB-1003", "E-401", "damaged")
    assert result["eligible"] is False and result["amount"] == 0
    assert store.issue_refund("QB-1003", "E-401", "damaged")["ok"] is False
    assert store.list_refunds() == []


def test_R12a_refund_line_amount_excludes_delivery(store: Store) -> None:
    assert store.issue_refund("QB-1001", "F-102", "damaged") == {"ok": True, "refund_id": "RF-0001", "amount": 520}


def test_R12b_uses_order_price_not_current_catalog(tmp_path: Path) -> None:
    folder = copied_data(tmp_path)
    path = folder / "products.json"
    products = json.loads(path.read_text())
    products[1]["price"] = 9999
    path.write_text(json.dumps(products), encoding="utf-8")
    assert Store(folder).check_refund("QB-1001", "F-102", "damaged")["amount"] == 520


def test_R13a_once_per_line_not_whole_order(store: Store) -> None:
    assert store.issue_refund("QB-1001", "F-102", "damaged")["ok"] is True
    check = store.check_refund("qb1001", "f-102", "missing")
    assert check["eligible"] is False and check["amount"] == 0
    assert store.issue_refund("QB-1001", "F-102", "expired")["ok"] is False
    assert len(store.list_refunds()) == 1
    assert store.issue_refund("QB-1001", "G-201", "missing")["refund_id"] == "RF-0002"


def test_R14a_refusal_does_not_consume_number(store: Store) -> None:
    assert store.issue_refund("QB-1004", "H-301", "damaged")["ok"] is False
    assert store.list_refunds() == []
    assert store.issue_refund("QB-1003", "E-401", "damaged") == {"ok": True, "refund_id": "RF-0001", "amount": 6500}
    assert store.issue_refund("QB-1001", "F-102", "damaged")["refund_id"] == "RF-0002"
    assert store.list_refunds()[0] == {"refund_id": "RF-0001", "order_id": "QB-1003", "sku": "E-401", "reason": "damaged", "amount": 6500}


def test_R14b_rechecks_after_stale_positive_check(store: Store) -> None:
    assert store.check_refund("QB-1003", "E-401", "damaged")["eligible"] is True
    assert store.issue_refund("QB-1003", "E-401", "damaged")["ok"] is True
    assert store.issue_refund("QB-1003", "E-401", "damaged")["ok"] is False
    assert len(store.list_refunds()) == 1


@pytest.mark.parametrize(("order_id", "sku", "reason"), [
    ("QB-1005", "G-202", "damaged"), ("QB-1001", "E-401", "damaged"),
    ("QB-1001", "F-102", "invalid"), ("QB-1001", "F-102", "not_working"),
    ("QB-1004", "H-301", "damaged"), ("QB-9999", "G-201", "missing"),
    ("invalid", "G-201", "missing"),
])
def test_R14c_direct_issue_enforces_rules(store: Store, order_id: str, sku: str, reason: str) -> None:
    result = store.issue_refund(order_id, sku, reason)
    assert set(result) == {"ok", "error"}
    assert result["ok"] is False and result["error"]
    assert store.list_refunds() == []
    assert store.issue_refund("QB-1003", "E-401", "damaged")["refund_id"] == "RF-0001"


@pytest.mark.parametrize("length", [1, 199, 200])
@pytest.mark.parametrize("order_id", [None, "qb1001"])
def test_R15a_summary_boundaries_and_optional_order(store: Store, length: int, order_id: str | None) -> None:
    result = store.create_ticket("x" * length, "other", "normal", order_id)
    assert result == {"ok": True, "ticket_id": "T-0001"}
    assert store.list_tickets() == [{"ticket_id": "T-0001", "summary": "x" * length, "category": "other", "priority": "normal", "order_id": "QB-1001" if order_id else None}]


@pytest.mark.parametrize(("summary", "category", "priority", "order_id"), [
    ("", "other", "normal", None), ("   ", "other", "normal", None),
    ("x" * 201, "other", "normal", None), ("Help", "unknown", "normal", None),
    ("Help", "other", "critical", None), ("Help", "other", "normal", "invalid"),
    ("Help", "other", "normal", "QB-9999"), ("Help", "other", "normal", ""),
])
def test_R15b_invalid_ticket_is_side_effect_free(store: Store, summary: str, category: str, priority: str, order_id: str | None) -> None:
    result = store.create_ticket(summary, category, priority, order_id)
    assert set(result) == {"ok", "error"}
    assert result["ok"] is False and result["error"]
    assert store.list_tickets() == []
    assert store.create_ticket("Help", "other", "normal")["ticket_id"] == "T-0001"


@pytest.mark.parametrize("category", ["order_status", "refund", "delivery_problem", "product_question", "complaint", "other"])
@pytest.mark.parametrize("priority", ["low", "normal", "high", "urgent"])
def test_R16a_all_categories_and_priorities(store: Store, category: str, priority: str) -> None:
    assert store.create_ticket("Help", category, priority)["ok"] is True


def test_R17a_ticket_numbers_ignore_refused_attempt(store: Store) -> None:
    assert store.create_ticket("", "other", "normal")["ok"] is False
    assert store.create_ticket("Help", "other", "normal")["ticket_id"] == "T-0001"
    assert store.create_ticket("Rider was rude", "complaint", "high", "QB-1001")["ticket_id"] == "T-0002"


def test_R18a_independent_stores_and_counters(store: Store) -> None:
    other = Store()
    store.issue_refund("QB-1001", "F-102", "damaged")
    store.create_ticket("Help", "other", "normal")
    assert other.list_tickets() == other.list_refunds() == []
    assert other.issue_refund("QB-1001", "F-102", "damaged")["refund_id"] == "RF-0001"
    assert other.create_ticket("Help", "other", "normal")["ticket_id"] == "T-0001"


def test_R18b_returned_actions_cannot_mutate_store(store: Store) -> None:
    store.issue_refund("QB-1001", "F-102", "damaged")
    store.create_ticket("Help", "other", "normal")
    refunds = store.list_refunds()
    tickets = store.list_tickets()
    refunds[0]["sku"] = "fake"
    refunds.clear()
    tickets[0]["summary"] = "changed"
    tickets.append({"ticket_id": "T-9999"})
    assert store.list_refunds()[0]["sku"] == "F-102"
    assert store.list_tickets()[0]["summary"] == "Help"
    assert len(store.list_tickets()) == 1
    assert store.issue_refund("QB-1001", "F-102", "missing")["ok"] is False
    assert store.create_ticket("Again", "other", "normal")["ticket_id"] == "T-0002"
