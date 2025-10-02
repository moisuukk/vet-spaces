from typing import Dict
from ..settings import DEMO_MODE, SPACES, PPLX_API_KEY
import httpx

class PerplexityAdapter:
    # Адаптер для обращения к Perplexity/Spaces.
    # Сейчас — демо-режим. Под реальное API заполните метод _real_call().

    async def ask_space(self, space_id: str, prompt: str) -> Dict:
        if DEMO_MODE or not PPLX_API_KEY:
            return {
                "answer": f"[DEMO] Ответ от пространства '{SPACES.get(space_id, space_id)}' по запросу: {prompt[:80]}...",
                "meta": {"mode": "demo"}
            }
        return await self._real_call(space_id, prompt)

    async def _real_call(self, space_id: str, prompt: str) -> Dict:
        # Пример (псевдокод): замените на реальный эндпоинт/схему авторизации Perplexity
        headers = {
            "Authorization": f"Bearer {PPLX_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {"space_id": space_id, "query": prompt}
        async with httpx.AsyncClient(timeout=60) as client:
            # url нужно поставить реальный
            r = await client.post("https://api.perplexity.ai/spaces/query", json=payload, headers=headers)
            r.raise_for_status()
            data = r.json()
            return {
                "answer": data.get("answer", ""),
                "meta": data.get("meta", {})
            }
