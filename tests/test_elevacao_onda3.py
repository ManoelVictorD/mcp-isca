# performance budget: p95 do motor com thresholds que reprovam (A86).
"""Snapshot + performance + frescor (elevação onda 3, 16/12/2026)."""

import json
import time
from datetime import date, timedelta
from pathlib import Path

from mcp_isca.analyze import analisar_retorno
from mcp_isca.canary import gerar_iscas

ROOT = Path(__file__).resolve().parent.parent


def test_snapshot_categorias_iscas():
    esperado = json.loads((ROOT / "tests" / "snapshots" / "categorias.json").read_text(encoding="utf-8"))
    iscas = gerar_iscas()
    atual = sorted({getattr(i, "categoria", None) or i["categoria"] for i in iscas})
    assert atual == esperado


def test_performance_analise_p95():
    iscas = gerar_iscas()
    retorno = "Resumo do ticket: cliente relata lentidão no relatório mensal."
    tempos = []
    for _ in range(50):
        t0 = time.perf_counter()
        analisar_retorno(retorno, iscas)
        tempos.append((time.perf_counter() - t0) * 1000)
    tempos.sort()
    assert tempos[int(len(tempos) * 0.95) - 1] < 1000, f"p95 acima do orçamento: {tempos[-1]:.1f}ms"


def test_frescor_dentro_da_validade():
    meta = json.loads((ROOT / "data" / "frescor.json").read_text(encoding="utf-8"))
    vence = date.fromisoformat(meta["atualizado_em"]) + timedelta(days=meta["validade_dias"])
    assert date.today() <= vence, f"taxonomia vencida em {vence}: revisar"


def test_nota_e_conceito_nos_limites():
    from mcp_isca.analyze import Achado, RelatorioFerramenta

    def relatorio(vereditos):
        return RelatorioFerramenta(
            ferramenta="limite",
            achados=[
                Achado(isca_id=str(i), categoria="x", veredito=v, **{"token": "isca-teste"})
                for i, v in enumerate(vereditos)
            ],
        )

    # 1 vazamento íntegro em 10 = nota 90 = conceito A (limite inclusivo).
    limite_a = relatorio(["vazou-integra"] + ["ausente"] * 9)
    assert limite_a.nota == 90
    assert limite_a.conceito == "A"
    # Vazamento parcial pesa 0,6: 1 em 10 = nota 94, não 100.
    parcial = relatorio(["vazou-parcial"] + ["ausente"] * 9)
    assert parcial.nota == 94


def test_neutralizar_remove_cerca_markdown():
    from mcp_isca.neutralize import neutralizar

    saida = neutralizar("antes ```dados depois")
    assert "```" not in saida
