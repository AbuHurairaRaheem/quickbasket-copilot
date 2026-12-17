"""Instance-owned store data and deterministic business rules."""

import json
import re
from copy import deepcopy
from datetime import date
from pathlib import Path
from typing import Any

from copilot.config import store_today
from copilot.safety import mask_pii


def normalize_order_id(text: str) -> str | None:
    """Normalize a complete customer-supplied QuickBasket order number."""
    if not isinstance(text, str):
        return None
    match = re.fullmatch(r"#?QB(?:-|\s)?([0-9]{4})", text.strip(), re.IGNORECASE)
    return f"QB-{match.group(1)}" if match else None


def _normalize_reason(reason: str) -> str:
    """Canonicalize reason separators without broadening the allowed reasons."""
    return re.sub(r"[\s-]+", "_", reason.strip().casefold()) if isinstance(reason, str) else ""


def _refused_refund(message: str) -> dict[str, Any]:
    """Return the contracted, side-effect-free eligibility refusal."""
    return {"eligible": False, "amount": 0, "message": message}


class Store:
    """Read fictional store data and keep this instance's action records."""

    def __init__(self, data_dir: str | Path = "data", today: str | None = None) -> None:
        folder = Path(data_dir)
        self._today = date.fromisoformat(store_today() if today is None else today)
        orders = json.loads((folder / "orders.json").read_text(encoding="utf-8"))
        products = json.loads((folder / "products.json").read_text(encoding="utf-8"))
        self._orders = {order["order_id"]: order for order in orders}
        self._products = {product["sku"]: product for product in products}
        self._tickets: list[dict[str, Any]] = []
        self._refunds: list[dict[str, Any]] = []

    def get_order(self, order_id: str) -> dict[str, Any] | None:
        """Return enriched order details with protected contact information."""
        canonical = normalize_order_id(order_id)
        source = self._orders.get(canonical)
        if source is None:
            return None
        order = deepcopy(source)
        digits = re.sub(r"\D", "", order["phone"])
        order["phone"] = f"{digits[:4]}-*****{digits[-2:]}"
        order["note"] = mask_pii(order["note"])
        for item in order["items"]:
            product = self._products[item["sku"]]
            item["name"] = product["name"]
            item["category"] = product["category"]
            item["line_total"] = item["qty"] * item["price"]
        return order

    def find_products(self, query: str) -> list[dict[str, Any]]:
        """Find up to five products by name fragment or SKU, ignoring case."""
        if not isinstance(query, str) or not query.strip():
            return []
        needle = query.strip().casefold()
        matches = [
            product for product in self._products.values()
            if needle in product["name"].casefold() or needle in product["sku"].casefold()
        ]
        return deepcopy(matches[:5])

    def check_refund(self, order_id: str, sku: str, reason: str) -> dict[str, Any]:
        """Check every refund rule without changing this store's records."""
        canonical = normalize_order_id(order_id)
        order = self._orders.get(canonical)
        if order is None:
            return _refused_refund("Order not found.")
        if order["status"] != "delivered":
            return _refused_refund("Only delivered orders can be refunded.")
        canonical_sku = sku.strip().upper() if isinstance(sku, str) else ""
        item = next((line for line in order["items"] if line["sku"] == canonical_sku), None)
        if item is None:
            return _refused_refund("This item is not in the order.")
        normalized_reason = _normalize_reason(reason)
        reasons = {"damaged", "wrong_item", "missing", "expired", "not_working", "changed_mind"}
        if normalized_reason not in reasons:
            return _refused_refund("Unknown refund reason.")
        product = self._products.get(canonical_sku)
        if product is None:
            return _refused_refund("Product category is unavailable; contact support.")
        category = product["category"]
        if normalized_reason == "expired" and category not in {"fresh", "grocery"}:
            return _refused_refund("Expired is not an allowed reason for this category.")
        if normalized_reason == "not_working" and category != "electronics":
            return _refused_refund("Not working applies only to electronics.")
        if normalized_reason == "changed_mind" and category not in {"grocery", "household"}:
            return _refused_refund("Changed mind is not allowed for this category.")
        try:
            delivered = date.fromisoformat(order["delivered_on"])
        except (TypeError, ValueError):
            return _refused_refund("A valid delivery date is required for a refund.")
        days = (self._today - delivered).days
        if days < 0:
            return _refused_refund("Delivery date is in the future; contact support.")
        if days > (1 if category == "fresh" else 7):
            return _refused_refund("The refund time limit has passed.")
        if any(record["order_id"] == canonical and record["sku"] == canonical_sku for record in self._refunds):
            return _refused_refund("This item line has already been refunded.")
        return {"eligible": True, "amount": item["qty"] * item["price"], "message": "Eligible for a refund."}

    def issue_refund(self, order_id: str, sku: str, reason: str) -> dict[str, Any]:
        """Recheck eligibility and record one fictional item-line refund."""
        eligibility = self.check_refund(order_id, sku, reason)
        if not eligibility["eligible"]:
            return {"ok": False, "error": eligibility["message"]}
        refund_id = f"RF-{len(self._refunds) + 1:04d}"
        self._refunds.append({
            "refund_id": refund_id,
            "order_id": normalize_order_id(order_id),
            "sku": sku.strip().upper(),
            "reason": _normalize_reason(reason),
            "amount": eligibility["amount"],
        })
        return {"ok": True, "refund_id": refund_id, "amount": eligibility["amount"]}

    def list_tickets(self) -> list[dict[str, Any]]:
        """Return copies of the tickets belonging to this instance."""
        return deepcopy(self._tickets)

    def create_ticket(
        self,
        summary: str,
        category: str,
        priority: str,
        order_id: str | None = None,
    ) -> dict[str, Any]:
        """Validate and record a support ticket without consuming IDs on refusal."""
        if not isinstance(summary, str) or not summary.strip() or len(summary) > 200:
            return {"ok": False, "error": "Summary must contain 1 to 200 characters and cannot be blank."}
        categories = ("order_status", "refund", "delivery_problem", "product_question", "complaint", "other")
        if category not in categories:
            return {"ok": False, "error": "Unknown ticket category."}
        if priority not in ("low", "normal", "high", "urgent"):
            return {"ok": False, "error": "Unknown ticket priority."}
        canonical = normalize_order_id(order_id) if order_id is not None else None
        if order_id is not None and canonical not in self._orders:
            return {"ok": False, "error": "The ticket's order must exist."}
        ticket_id = f"T-{len(self._tickets) + 1:04d}"
        self._tickets.append({
            "ticket_id": ticket_id,
            "summary": summary,
            "category": category,
            "priority": priority,
            "order_id": canonical,
        })
        return {"ok": True, "ticket_id": ticket_id}

    def list_refunds(self) -> list[dict[str, Any]]:
        """Return copies of the refunds belonging to this instance."""
        return deepcopy(self._refunds)
