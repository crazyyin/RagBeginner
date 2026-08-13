from dataclasses import dataclass
from typing import Protocol

from openai import OpenAI, OpenAIError

from src.config import settings


DEFAULT_SYSTEM_PROMPT = "You are a helpful assistant."


class LLMConfigError(RuntimeError):
    pass


class LLMProviderError(RuntimeError):
    pass


class ChatLLM(Protocol):
    def generate(
        self,
        prompt: str,
        *,
        system_prompt: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        pass


@dataclass(frozen=True)
class OpenAIChatLLM:
    api_key: str
    model: str
    base_url: str = ""
    timeout_seconds: float = 60.0

    def __post_init__(self) -> None:
        if not self.api_key:
            raise LLMConfigError("OPENAI_API_KEY is required for the OpenAI LLM.")

        client_options = {
            "api_key": self.api_key,
            "timeout": self.timeout_seconds,
        }
        if self.base_url:
            client_options["base_url"] = self.base_url

        object.__setattr__(self, "_client", OpenAI(**client_options))

    def generate(
        self,
        prompt: str,
        *,
        system_prompt: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        if not prompt.strip():
            raise ValueError("prompt cannot be empty.")

        messages = [
            {
                "role": "system",
                "content": system_prompt or DEFAULT_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": prompt,
            },
        ]

        try:
            response = self._client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature
                if temperature is not None
                else settings.llm_temperature,
                max_tokens=max_tokens
                if max_tokens is not None
                else settings.llm_max_tokens,
            )
        except OpenAIError as exc:
            raise LLMProviderError(f"OpenAI request failed: {exc}") from exc

        content = response.choices[0].message.content
        if not content:
            raise LLMProviderError("OpenAI returned an empty response.")

        return content.strip()


def get_llm() -> ChatLLM:
    provider = settings.llm_provider.lower()

    if provider == "openai":
        return OpenAIChatLLM(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
            model=settings.openai_chat_model,
            timeout_seconds=settings.llm_timeout_seconds,
        )

    raise LLMConfigError(f"Unsupported LLM_PROVIDER: {settings.llm_provider}")


def generate_answer(
    prompt: str,
    *,
    system_prompt: str | None = None,
    temperature: float | None = None,
    max_tokens: int | None = None,
) -> str:
    llm = get_llm()
    return llm.generate(
        prompt,
        system_prompt=system_prompt,
        temperature=temperature,
        max_tokens=max_tokens,
    )
