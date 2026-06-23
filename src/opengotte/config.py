import os
import tomllib
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, Field

ProviderName = Literal["ollama", "llama_cpp", "openai", "groq", "gemini"]

DEFAULT_CONFIG_PATH = Path("configs/default.toml")


class LLMConfig(BaseModel):
    provider: ProviderName = "ollama"
    model: str = "llama3.2"
    base_url: str | None = None
    api_key: str | None = None
    temperature: float = Field(default=0.2, ge=0)
    max_tokens: int | None = Field(default=None, gt=0)
    timeout_seconds: float = Field(default=120.0, gt=0)


class AppConfig(BaseModel):
    llm: LLMConfig = Field(default_factory=LLMConfig)


def load_config(path: Path | None = None) -> AppConfig:
    config_path = path or Path(os.getenv("OPENGOTTE_CONFIG", DEFAULT_CONFIG_PATH))
    data: dict[str, Any] = {}
    if config_path.exists():
        data = tomllib.loads(config_path.read_text())

    config = AppConfig.model_validate(data)
    return _apply_env_overrides(config)


def _apply_env_overrides(config: AppConfig) -> AppConfig:
    llm_data = config.llm.model_dump()
    overrides = {
        "provider": os.getenv("OPENGOTTE_PROVIDER"),
        "model": os.getenv("OPENGOTTE_MODEL"),
        "base_url": os.getenv("OPENGOTTE_BASE_URL"),
        "api_key": _provider_api_key(llm_data["provider"]),
    }
    for key, value in overrides.items():
        if value:
            llm_data[key] = value
    return AppConfig(llm=LLMConfig.model_validate(llm_data))


def _provider_api_key(provider: str) -> str | None:
    provider_env = f"{provider.upper()}_API_KEY"
    if provider in {"openai", "llama_cpp"}:
        return os.getenv("OPENGOTTE_API_KEY") or os.getenv(provider_env) or os.getenv("OPENAI_API_KEY")
    return os.getenv("OPENGOTTE_API_KEY") or os.getenv(provider_env)
