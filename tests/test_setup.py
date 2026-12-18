"""Required S1-S7 setup checks, with no real model, key or project .env."""

import json
import os
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path
from types import ModuleType
from typing import Any
from unittest.mock import Mock

import pytest
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from tests.fakes import FakeChatModel


@pytest.fixture
def config_module() -> ModuleType:
    from copilot import config

    return config


@pytest.fixture
def configured_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GOOGLE_API_KEY", "unit-test-placeholder-not-a-real-key")
    monkeypatch.setenv("MODEL", "google_genai:unit-test-model")
    monkeypatch.setenv("REQUESTS_PER_MINUTE", "6")


def test_S1a_required_versions() -> None:
    assert sys.version_info[:2] in {(3, 12), (3, 13)}
    release = tuple(int(part) for part in version("langchain").split(".")[:2])
    assert release[0] == 1 and release >= (1, 7)
    for package in ("langgraph", "langchain-google-genai", "python-dotenv", "pytest"):
        assert version(package)
    pins = Path("requirements.txt").read_text(encoding="utf-8").splitlines()
    assert pins and all("==" in pin for pin in pins if pin.strip())


def test_S2a_package_and_paths() -> None:
    assert Path("copilot/__init__.py").is_file()
    assert Path("tests/fakes.py").is_file()
    for folder in ("data", "evals", "specs"):
        assert Path(folder).is_dir()


def test_S3a_environment_precedence(
    config_module: ModuleType,
    configured_env: None,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A temporary env file is used instead of the private project .env."""
    from dotenv import load_dotenv

    env_file = tmp_path / "settings.env"
    env_file.write_text(
        "MODEL=google_genai:from-file\nGOOGLE_API_KEY=other-dummy\nREQUESTS_PER_MINUTE=2\nSTORE_TODAY=2026-12-30\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("PYTHON_DOTENV_DISABLED", "0")

    def load_test_file(*args: object, **kwargs: Any) -> bool:
        return load_dotenv(env_file, override=kwargs.get("override", False))

    factory = Mock(return_value=object())
    monkeypatch.setattr(config_module, "load_dotenv", load_test_file)
    monkeypatch.setattr(config_module, "init_chat_model", factory)
    config_module.get_model()
    assert factory.call_args.kwargs["model"] == "google_genai:unit-test-model"
    assert factory.call_args.kwargs["api_key"] == "unit-test-placeholder-not-a-real-key"
    assert config_module.store_today() == "2026-12-21"


def test_S3b_private_files_ignored() -> None:
    paths = [".env", ".venv/example", "logs/example.jsonl"]
    result = subprocess.run(["git", "check-ignore", *paths], capture_output=True, text=True, check=True)
    assert set(result.stdout.splitlines()) == set(paths)
    tracked = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
    assert not any(path == ".env" or path.startswith((".venv/", "logs/")) for path in tracked)


def test_S4a_model_factory_configuration(
    config_module: ModuleType, configured_env: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    expected_model = object()
    factory = Mock(return_value=expected_model)
    monkeypatch.setattr(config_module, "init_chat_model", factory)
    assert config_module.get_model() is expected_model
    factory.assert_called_once()
    args = factory.call_args.kwargs
    assert args["model"] == "google_genai:unit-test-model"
    assert args["api_key"] == "unit-test-placeholder-not-a-real-key"
    assert 1 <= args["max_retries"] <= 6
    assert "temperature" not in args


def test_S4a_factory_initialization_error_hides_secret(
    config_module: ModuleType, configured_env: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        config_module, "init_chat_model", Mock(side_effect=ValueError("bad unit-test-placeholder-not-a-real-key"))
    )
    with pytest.raises(ValueError) as error:
        config_module.get_model()
    assert "unit-test-placeholder-not-a-real-key" not in str(error.value)


@pytest.mark.parametrize("name", ["GOOGLE_API_KEY", "MODEL"])
@pytest.mark.parametrize("value", [None, "", "   "])
def test_S4b_missing_settings(
    config_module: ModuleType, configured_env: None, monkeypatch: pytest.MonkeyPatch, name: str, value: str | None
) -> None:
    if value is None:
        monkeypatch.delenv(name)
    else:
        monkeypatch.setenv(name, value)
    factory = Mock(side_effect=AssertionError("Provider must not initialize"))
    monkeypatch.setattr(config_module, "init_chat_model", factory)
    with pytest.raises(ValueError, match=name):
        config_module.get_model()
    factory.assert_not_called()


def test_S4c_store_date(config_module: ModuleType, monkeypatch: pytest.MonkeyPatch) -> None:
    assert config_module.store_today() == "2026-12-21"
    monkeypatch.setenv("STORE_TODAY", "2026-12-25")
    assert config_module.store_today() == "2026-12-25"


@pytest.mark.parametrize("value", ["", "tomorrow", "2026-02-30", "20261221"])
def test_S4c_invalid_store_date(config_module: ModuleType, monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("STORE_TODAY", value)
    with pytest.raises(ValueError, match="STORE_TODAY"):
        config_module.store_today()


def test_S4c_default_project_date(config_module: ModuleType, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("STORE_TODAY")
    assert config_module.store_today() == "2026-12-21"


@pytest.mark.parametrize("rate", ["6", "12", "0.5"])
def test_S4d_rate_limiter(
    config_module: ModuleType, configured_env: None, monkeypatch: pytest.MonkeyPatch, rate: str
) -> None:
    factory = Mock(return_value=object())
    monkeypatch.setenv("REQUESTS_PER_MINUTE", rate)
    monkeypatch.setattr(config_module, "init_chat_model", factory)
    config_module.get_model()
    limiter = factory.call_args.kwargs["rate_limiter"]
    assert limiter.requests_per_second == pytest.approx(float(rate) / 60)
    assert limiter.max_bucket_size == 1


@pytest.mark.parametrize("rate", ["", "no", "0", "-2", "nan", "inf", "-inf"])
def test_S4e_invalid_rate(
    config_module: ModuleType, configured_env: None, monkeypatch: pytest.MonkeyPatch, rate: str
) -> None:
    factory = Mock(side_effect=AssertionError("Provider must not initialize"))
    monkeypatch.setenv("REQUESTS_PER_MINUTE", rate)
    monkeypatch.setattr(config_module, "init_chat_model", factory)
    with pytest.raises(ValueError, match="REQUESTS_PER_MINUTE"):
        config_module.get_model()
    factory.assert_not_called()


def test_S5a_clear_configuration_error(config_module: ModuleType, capsys: pytest.CaptureFixture[str]) -> None:
    assert config_module.main() == 1
    captured = capsys.readouterr()
    assert "GOOGLE_API_KEY" in captured.err
    assert "Traceback" not in captured.err


def test_S5b_check_invokes_once_and_prints_reply(
    config_module: ModuleType, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    model = Mock()
    model.invoke.return_value = AIMessage(content="QuickBasket configuration ready.")
    monkeypatch.setattr(config_module, "get_model", lambda: model)
    assert config_module.main() == 0
    model.invoke.assert_called_once()
    assert capsys.readouterr().out.strip() == "QuickBasket configuration ready."


def test_S5c_provider_error_hides_secret(
    config_module: ModuleType, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    model = Mock()
    model.invoke.side_effect = RuntimeError("provider error with unit-test-private-secret")
    monkeypatch.setattr(config_module, "get_model", lambda: model)
    assert config_module.main() == 1
    captured = capsys.readouterr()
    assert "unit-test-private-secret" not in captured.out + captured.err
    assert "Traceback" not in captured.err
    assert "failed" in captured.err.lower()


def test_S5d_module_missing_key_stops_clearly() -> None:
    environment = dict(os.environ, GOOGLE_API_KEY="", MODEL="google_genai:unit-test-model", PYTHON_DOTENV_DISABLED="1")
    result = subprocess.run(
        [sys.executable, "-m", "copilot.config"], env=environment, capture_output=True, text=True, timeout=20
    )
    assert result.returncode == 1
    assert "GOOGLE_API_KEY" in result.stderr
    assert "Traceback" not in result.stderr


def test_S6a_fake_inside_agent_calls_tool() -> None:
    executed: list[str] = []

    def echo_order(order_id: str) -> str:
        """Return a fictional order identifier for the setup tool-loop test."""
        executed.append(order_id)
        return f"Order {order_id}: delivered"

    model = FakeChatModel(responses=[
        AIMessage(content="", tool_calls=[{"name": "echo_order", "args": {"order_id": "QB-1001"}, "id": "setup-call-1"}]),
        "Your order was delivered.",
    ])
    agent = create_agent(model=model, tools=[echo_order])
    result = agent.invoke({"messages": [HumanMessage(content="Where is QB-1001?")]})
    assert executed == ["QB-1001"]
    assert len(model.calls) == 2
    assert any(isinstance(message, ToolMessage) and message.tool_call_id == "setup-call-1" and "delivered" in message.content for message in model.calls[1])
    assert result["messages"][-1].content == "Your order was delivered."


def test_S6b_fake_instances_isolated() -> None:
    script = [AIMessage(content="ready")]
    first = FakeChatModel(responses=script)
    second = FakeChatModel(responses=script)
    first.invoke("first chat")
    assert len(first.calls) == 1 and second.calls == []
    first.responses[0].content = "changed"
    assert second.invoke("second chat").content == "ready"
    assert script[0].content == "ready"


def test_S6c_script_exhausted() -> None:
    model = FakeChatModel(responses=[])
    with pytest.raises(RuntimeError, match="exhausted"):
        model.invoke("hello")
    assert len(model.calls) == 1


def test_S6d_history_is_a_defensive_copy() -> None:
    message = HumanMessage(content="original")
    model = FakeChatModel(responses=["reply"])
    model.invoke([message])
    message.content = "changed"
    assert model.calls[0][0].content == "original"


def test_S7a_data_counts() -> None:
    assert len(json.loads(Path("data/orders.json").read_text(encoding="utf-8"))) == 25
    assert len(json.loads(Path("data/products.json").read_text(encoding="utf-8"))) == 20
    assert Path("data/policies.md").read_text(encoding="utf-8").strip()
