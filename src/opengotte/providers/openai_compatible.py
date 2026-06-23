from dataclasses import dataclass
from typing import Any

import httpx

from opengotte.llm.types import ChatRequest, ChatResponse


@dataclass(frozen=True)
class OpenAICompatibleProvider:
    name: str
    model: str
    base_url: str
    api_key: str | None = None
    timeout_seconds: float = 120.0

    async def chat(self, request: ChatRequest) -> ChatResponse:
        payload: dict[str, Any] = {
            "model": request.model or self.model,
            "messages": [message.model_dump() for message in request.messages],
        }
        if request.temperature is not None:
            payload["temperature"] = request.temperature
        if request.max_tokens is not None:
            payload["max_tokens"] = request.max_tokens

        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            response = await client.post(
                f"{self.base_url.rstrip('/')}/chat/completions",
                json=payload,
                headers=headers,
            )
            response.raise_for_status()
            data = response.json()

        content = data["choices"][0]["message"]["content"]
        return ChatResponse(
            content=content,
            model=str(data.get("model") or payload["model"]),
            provider=self.name,
            raw=data,
        )
