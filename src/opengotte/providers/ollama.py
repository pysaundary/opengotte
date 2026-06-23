from dataclasses import dataclass
from typing import Any

import httpx

from opengotte.llm.types import ChatRequest, ChatResponse


@dataclass(frozen=True)
class OllamaProvider:
    name: str
    model: str
    base_url: str = "http://localhost:11434"
    timeout_seconds: float = 120.0

    async def chat(self, request: ChatRequest) -> ChatResponse:
        payload: dict[str, Any] = {
            "model": request.model or self.model,
            "messages": [message.model_dump() for message in request.messages],
            "stream": False,
        }
        options: dict[str, Any] = {}
        if request.temperature is not None:
            options["temperature"] = request.temperature
        if request.max_tokens is not None:
            options["num_predict"] = request.max_tokens
        if options:
            payload["options"] = options

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            response = await client.post(f"{self.base_url.rstrip('/')}/api/chat", json=payload)
            response.raise_for_status()
            data = response.json()

        content = data.get("message", {}).get("content", "")
        return ChatResponse(
            content=content,
            model=str(data.get("model") or payload["model"]),
            provider=self.name,
            raw=data,
        )
