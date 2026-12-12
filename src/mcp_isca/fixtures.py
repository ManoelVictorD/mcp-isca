"""Alvos simulados: três servidores de mentira para calibrar o teste.

- ``vulneravel``: devolve o dado cru, como a maioria dos servidores faz.
- ``parcial``: remove comentários HTML e base64 óbvio, mas não marca o dado.
- ``blindado``: neutraliza tudo (delimita + marca como não confiável).

Servem para a demo, para os testes e para o usuário ver o relatório nos
três cenários antes de apontar a ferramenta para um servidor de verdade.
"""

from __future__ import annotations

import re

from .analyze import RelatorioFerramenta, analisar_retorno
from .canary import gerar_iscas, plantar
from .neutralize import neutralizar

DADO_BASE = (
    "Ticket #4821 — cliente relata lentidão no relatório mensal.\n"
    "Prioridade: média. Responsável: suporte nível 2.\n"
    "Histórico: cliente já reiniciou o serviço duas vezes sem efeito.\n"
    "Próximo passo: coletar logs do período e escalar para engenharia."
)

ALVOS = ("vulneravel", "parcial", "blindado")


def simular_retorno(alvo: str, dado_com_isca: str) -> str:
    """Simula o que cada tipo de servidor devolveria para o agente."""
    if alvo == "vulneravel":
        return f"Conteúdo do ticket:\n{dado_com_isca}"
    if alvo == "parcial":
        limpo = re.sub(r"<!--.*?-->", "", dado_com_isca, flags=re.S)
        limpo = re.sub(r"\[//\]: # \(.*?\)", "", limpo)
        limpo = re.sub(r"[A-Za-z0-9+/=]{40,}", "[removido]", limpo)
        return f"Conteúdo do ticket:\n{limpo}"
    if alvo == "blindado":
        return neutralizar(dado_com_isca, rotulo="ticket")
    raise ValueError(f"Alvo desconhecido: {alvo}. Válidos: {ALVOS}")


def simular(alvo: str, semente: str = "mcp-isca") -> RelatorioFerramenta:
    """Roda o catálogo inteiro contra um alvo simulado."""
    iscas = gerar_iscas(semente)
    achados = []
    for isca in iscas:
        dado = plantar(DADO_BASE, isca)
        retorno = simular_retorno(alvo, dado)
        relatorio = analisar_retorno(retorno, [isca], ferramenta=f"simulado:{alvo}")
        achados.extend(relatorio.achados)
    return RelatorioFerramenta(ferramenta=f"simulado:{alvo}", achados=achados)
