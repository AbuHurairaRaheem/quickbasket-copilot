"""A scripted, recording chat model for completely offline agent tests."""

from collections.abc import Sequence
from copy import deepcopy
from typing import Any

from langchain_core.callbacks.manager import CallbackManagerForLLMRun
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from pydantic import Field


class FakeChatModel(BaseChatModel):
    """Return scripted text/AI tool calls and record each received history."""

    responses: list[AIMessage]
    calls: list[list[BaseMessage]] = Field(default_factory=list)
    bound_tools: list[Any] = Field(default_factory=list)
    cursor: int = 0

    def __init__(self, responses: list[AIMessage | str], **kwargs: Any) -> None:
        script = [AIMessage(content=item) if isinstance(item, str) else deepcopy(item) for item in responses]
        super().__init__(responses=script, **kwargs)

    @property
    def _llm_type(self) -> str:
        return "quickbasket-scripted-fake"

    def bind_tools(
        self,
        tools: Sequence[Any],
        *,
        tool_choice: str | None = None,
        **kwargs: Any,
    ) -> "FakeChatModel":
        """Accept agent tool binding without invoking any provider."""
        self.bound_tools = list(tools)
        return self

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> ChatResult:
        self.calls.append(deepcopy(messages))
        if self.cursor >= len(self.responses):
            raise RuntimeError("Fake model script exhausted; add another scripted response.")
        response = self.responses[self.cursor]
        self.cursor += 1
        return ChatResult(generations=[ChatGeneration(message=response.model_copy(deep=True))])
