"""Data and date prerequisites only; full agent setup is a later checkpoint."""

import json
from pathlib import Path

import pytest

from copilot.config import store_today


def test_S7a_data_counts() -> None:
    assert len(json.loads(Path("data/orders.json").read_text(encoding="utf-8"))) == 25
    assert len(json.loads(Path("data/products.json").read_text(encoding="utf-8"))) == 20
    assert Path("data/policies.md").read_text(encoding="utf-8").strip()


def test_S4a_environment_date(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("STORE_TODAY", "2026-12-25")
    assert store_today() == "2026-12-25"


@pytest.mark.parametrize("value", ["", "tomorrow", "2026-02-30", "20261221"])
def test_S4b_date_validation(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("STORE_TODAY", value)
    with pytest.raises(ValueError, match="STORE_TODAY"):
        store_today()


def test_S4c_default_project_date(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("STORE_TODAY")
    assert store_today() == "2026-12-21"
