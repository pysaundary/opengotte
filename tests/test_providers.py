import pytest

from opengotte.config import LLMConfig
from opengotte.providers import build_provider, supported_providers
from opengotte.providers.gemini import GeminiProvider
from opengotte.providers.ollama import OllamaProvider
from opengotte.providers.openai_compatible import OpenAICompatibleProvider


def test_supported_providers() -> None:
    assert supported_providers() == ("ollama", "llama_cpp", "openai", "groq", "gemini")


def test_build_ollama_provider() -> None:
    provider = build_provider(LLMConfig(provider="ollama", model="llama3.2"))

    assert isinstance(provider, OllamaProvider)


def test_build_llama_cpp_provider() -> None:
    provider = build_provider(LLMConfig(provider="llama_cpp", model="local"))

    assert isinstance(provider, OpenAICompatibleProvider)


def test_openai_requires_api_key() -> None:
    with pytest.raises(ValueError, match="openai requires an API key"):
        build_provider(LLMConfig(provider="openai", model="gpt-4.1-mini"))


def test_build_gemini_provider() -> None:
    provider = build_provider(LLMConfig(provider="gemini", model="gemini-2.0-flash", api_key="key"))

    assert isinstance(provider, GeminiProvider)
