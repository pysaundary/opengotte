from opengotte.config import LLMConfig
from opengotte.llm.client import LLMProvider
from opengotte.providers.gemini import GeminiProvider
from opengotte.providers.ollama import OllamaProvider
from opengotte.providers.openai_compatible import OpenAICompatibleProvider


def supported_providers() -> tuple[str, ...]:
    return ("ollama", "llama_cpp", "openai", "groq", "gemini")


def build_provider(config: LLMConfig) -> LLMProvider:
    if config.provider == "ollama":
        return OllamaProvider(
            name="ollama",
            model=config.model,
            base_url=config.base_url or "http://localhost:11434",
            timeout_seconds=config.timeout_seconds,
        )
    if config.provider == "llama_cpp":
        return OpenAICompatibleProvider(
            name="llama_cpp",
            model=config.model,
            base_url=config.base_url or "http://localhost:8080/v1",
            api_key=config.api_key,
            timeout_seconds=config.timeout_seconds,
        )
    if config.provider == "openai":
        _require_api_key(config.provider, config.api_key)
        return OpenAICompatibleProvider(
            name="openai",
            model=config.model,
            base_url=config.base_url or "https://api.openai.com/v1",
            api_key=config.api_key,
            timeout_seconds=config.timeout_seconds,
        )
    if config.provider == "groq":
        _require_api_key(config.provider, config.api_key)
        return OpenAICompatibleProvider(
            name="groq",
            model=config.model,
            base_url=config.base_url or "https://api.groq.com/openai/v1",
            api_key=config.api_key,
            timeout_seconds=config.timeout_seconds,
        )
    if config.provider == "gemini":
        _require_api_key(config.provider, config.api_key)
        return GeminiProvider(
            name="gemini",
            model=config.model,
            api_key=config.api_key or "",
            base_url=config.base_url or "https://generativelanguage.googleapis.com/v1beta",
            timeout_seconds=config.timeout_seconds,
        )
    raise ValueError(f"Unsupported provider: {config.provider}")


def _require_api_key(provider: str, api_key: str | None) -> None:
    if not api_key:
        env_name = f"{provider.upper()}_API_KEY"
        msg = f"{provider} requires an API key. Set OPENGOTTE_API_KEY or {env_name}."
        raise ValueError(msg)
