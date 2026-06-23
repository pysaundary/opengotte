from typing import Protocol

from opengotte.llm.types import ChatRequest, ChatResponse


class LLMProvider(Protocol):
    name: str

    async def chat(self, request: ChatRequest) -> ChatResponse:
        """Return a chat completion for the given request."""
