"""Rate limit por tool (baseline M2): janela deslizante em memória."""

from __future__ import annotations

import time
from collections import defaultdict, deque

LIMITE_POR_MINUTO = 120
_janelas: dict[str, deque[float]] = defaultdict(deque)


def permitir(tool: str, agora: float | None = None) -> bool:
    agora = time.monotonic() if agora is None else agora
    janela = _janelas[tool]
    while janela and agora - janela[0] >= 60:
        janela.popleft()
    if len(janela) >= LIMITE_POR_MINUTO:
        return False
    janela.append(agora)
    return True
