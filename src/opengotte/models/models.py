from pydantic import BaseModel, Field

class LLMProfile(BaseModel):
    temperature: float = 0.2
    top_p: float = 0.95
    max_tokens: int = 4096

class LLMConfig(BaseModel):
    provider: str
    model: str
    profile: str = "general"

class OllamaConfig(BaseModel):
    base_url: str = "http://localhost:11434"

class LlamaCppConfig(BaseModel):
    base_url: str = "http://localhost:8080"

class OpenAIConfig(BaseModel):
    api_key: str = ""
    base_url: str = "https://api.openai.com/v1"

class AnthropicConfig(BaseModel):
    api_key: str = ""

class GeminiConfig(BaseModel):
    api_key: str = ""

class GroqConfig(BaseModel):
    api_key: str = ""

class UIConfig(BaseModel):
    theme: str = "default"
    show_banner: bool = True

class WorkspaceConfig(BaseModel):
    auto_detect_git: bool = True

class ProvidersConfig(BaseModel):
    ollama: OllamaConfig = Field(default_factory=OllamaConfig)
    llamacpp: LlamaCppConfig = Field(default_factory=LlamaCppConfig)
    openai: OpenAIConfig = Field(default_factory=OpenAIConfig)
    anthropic: AnthropicConfig = Field(default_factory=AnthropicConfig)
    gemini: GeminiConfig = Field(default_factory=GeminiConfig)
    groq: GroqConfig = Field(default_factory=GroqConfig)

class ProfilesConfig(BaseModel):
    coding: LLMProfile = Field(default_factory=LLMProfile)


    general: LLMProfile = Field(
        default_factory=lambda: LLMProfile(
            temperature=0.2,
            top_p=0.95,
            max_tokens=4096,
        )
    )

    creative: LLMProfile = Field(
        default_factory=lambda: LLMProfile(
            temperature=0.8,
            top_p=0.98,
            max_tokens=4096,
        )
    )


class Settings(BaseModel):
    llm: LLMConfig


    providers: ProvidersConfig = Field(
        default_factory=ProvidersConfig
    )
    
    profiles: ProfilesConfig = Field(
        default_factory=ProfilesConfig
    )
    
    ui: UIConfig = Field(
        default_factory=UIConfig
    )
    
    workspace: WorkspaceConfig = Field(
        default_factory=WorkspaceConfig
    )
    
    