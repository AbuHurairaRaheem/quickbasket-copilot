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

    def list_tickets(self) -> list[dict[str, Any]]:
        """Return copies of the tickets belonging to this instance."""
        return deepcopy(self._tickets)

    def list_refunds(self) -> list[dict[str, Any]]:
        """Return copies of the refunds belonging to this instance."""
        return deepcopy(self._refunds)
