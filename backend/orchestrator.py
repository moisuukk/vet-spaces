from typing import List
from .models import QueryResponse
from .settings import SPACES


def summarize(results: List[QueryResponse]) -> str:
    '''
    Простое слияние: делаем короткий консолидированный вывод.
    На проде можно заменить на chain-of-thought/LLM-сводку.
    '''
    lines = []
    for r in results:
        lines.append(f"- {r.space_name}: {r.answer[:300]}")
    header = "Сводка по результатам:
"
    return header + "
".join(lines)
