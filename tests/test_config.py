from pathlib import Path

from opengotte.config import load_config


def test_load_config_from_toml(tmp_path: Path) -> None:
    config_path = tmp_path / "config.toml"
    config_path.write_text(
        """
[llm]
provider = "ollama"
model = "qwen2.5-coder"
temperature = 0.1
"""
    )

    config = load_config(config_path)

    assert config.llm.provider == "ollama"
    assert config.llm.model == "qwen2.5-coder"
    assert config.llm.temperature == 0.1


def test_env_overrides_provider_and_model(tmp_path: Path, monkeypatch) -> None:
    config_path = tmp_path / "config.toml"
    config_path.write_text("[llm]\nprovider = \"ollama\"\nmodel = \"llama3.2\"\n")
    monkeypatch.setenv("OPENGOTTE_PROVIDER", "groq")
    monkeypatch.setenv("OPENGOTTE_MODEL", "llama-3.3-70b-versatile")
    monkeypatch.setenv("GROQ_API_KEY", "test-key")

    config = load_config(config_path)

    assert config.llm.provider == "groq"
    assert config.llm.model == "llama-3.3-70b-versatile"
    assert config.llm.api_key == "test-key"
