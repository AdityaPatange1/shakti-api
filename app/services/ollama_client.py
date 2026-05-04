from typing import Any

import httpx

from app.config import Settings


class OllamaClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def generate(self, prompt: str, system: str | None = None) -> str:
        payload: dict[str, Any] = {
            "model": self._settings.ollama_model,
            "prompt": prompt,
            "stream": False,
        }
        if system:
            payload["system"] = system

        async with httpx.AsyncClient(timeout=self._settings.ollama_timeout_seconds) as client:
            response = await client.post(f"{self._settings.ollama_base_url}/api/generate", json=payload)
            response.raise_for_status()
            data = response.json()
            return str(data.get("response", "")).strip()


class InMemoryOllamaClient:
    async def generate(self, prompt: str, system: str | None = None) -> str:
        if system:
            return f"[simulated:{system[:30]}] {prompt[:120]}"
        return f"[simulated] {prompt[:120]}"
