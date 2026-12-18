"""Environment-based model and fixed store-date configuration."""

import math
import os
import sys
from datetime import date
from pathlib import Path

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.rate_limiters import InMemoryRateLimiter


class ConfigurationError(ValueError):
    """A configuration problem safe to explain without exposing a secret."""


def _load_environment() -> None:
    """Read only this project's env file, preserving explicit environment."""
    load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=False)


def store_today() -> str:
    """Return the assigned store date, allowing an explicit environment value."""
    _load_environment()
    value = os.environ.get("STORE_TODAY", "2026-12-21").strip()
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ConfigurationError("STORE_TODAY must be a valid date in YYYY-MM-DD format.") from None
    if parsed.isoformat() != value:
        raise ConfigurationError("STORE_TODAY must be a valid date in YYYY-MM-DD format.")
    return value


def _required_setting(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise ConfigurationError(f"{name} is missing. Set it in your local .env file.")
    return value


def _requests_per_minute() -> float:
    try:
        value = float(os.environ.get("REQUESTS_PER_MINUTE", "6"))
    except ValueError:
        raise ConfigurationError("REQUESTS_PER_MINUTE must be a positive finite number.") from None
    if not math.isfinite(value) or value <= 0:
        raise ConfigurationError("REQUESTS_PER_MINUTE must be a positive finite number.")
    return value


def get_model() -> BaseChatModel:
    """Construct the configured model with retries and a non-bursting limiter."""
    _load_environment()
    key = _required_setting("GOOGLE_API_KEY")
    model_name = _required_setting("MODEL")
    rate = _requests_per_minute()
    limiter = InMemoryRateLimiter(requests_per_second=rate / 60, max_bucket_size=1)
    try:
        return init_chat_model(
            model=model_name,
            api_key=key,
            max_retries=3,
            timeout=30,
            rate_limiter=limiter,
        )
    except Exception:
        raise ConfigurationError(
            "Could not initialize MODEL. Check the model name and provider settings in your local .env."
        ) from None


def main() -> int:
    """Run the assignment's one-call model check with secret-safe errors."""
    try:
        model = get_model()
        reply = model.invoke("Reply briefly that the QuickBasket model connection is working.")
    except ConfigurationError as error:
        print(f"Configuration error: {error}", file=sys.stderr)
        return 1
    except Exception:
        print("Model check failed. Verify your free model, API key, network and quota.", file=sys.stderr)
        return 1
    print(reply.text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
