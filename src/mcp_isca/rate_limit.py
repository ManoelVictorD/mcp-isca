"""Rate limit por tool (baseline M2): janela deslizante em memória."""

from __future__ import annotations

import threading
import time
from collections import defaultdict, deque

LIMITE_POR_MINUTO = 120
_janelas: dict[str, deque[float]] = defaultdict(deque)
_trava = threading.Lock()


def permitir(tool: str, agora: float | None = None) -> bool:
    agora = time.monotonic() if agora is None else agora
    # Trava de 29/12/2026 (ESP-11): conferir e registrar na mesma secao
    # critica, para rajada paralela nao passar do teto por corrida.
    with _trava:
        janela = _janelas[tool]
        while janela and agora - janela[0] >= 60:
            janela.popleft()
        if len(janela) >= LIMITE_POR_MINUTO:
            return False
        janela.append(agora)
        return True
