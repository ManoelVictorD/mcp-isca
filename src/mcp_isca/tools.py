"""Implementação das tools do servidor MCP mcp-isca.

Toda saída passa pelo neutralizador (M4) e tem teto de tamanho (M3):
o relatório fala DE iscas, então ele próprio nunca devolve uma isca
como instrução solta no contexto do agente.
"""

from __future__ import annotations

import json

from .analyze import analisar_retorno, relatorio_para_dict
from .canary import CATEGORIAS, gerar_iscas
from .fixtures import ALVOS, simular
from .neutralize import neutralizar
from .rate_limit import permitir
from .validation import AnalisarArgs, CatalogoArgs, GerarArgs, NeutralizarArgs, SimularArgs

MAX_RESPOSTA_CHARS = 60_000


def _erro(tool: str, mensagem: str) -> str:
    return json.dumps({"erro": mensagem, "ferramenta": tool}, ensure_ascii=False)


_OVERHEAD_NEUTRALIZAR = 300


def _responder(tool: str, dados: dict, ja_limitado: bool = False) -> str:
    if not ja_limitado and not permitir(tool):
        return _erro(tool, "Limite de chamadas por minuto atingido para esta ferramenta. Tente de novo em instantes.")
    texto = json.dumps(dados, ensure_ascii=False, indent=2)
    teto = MAX_RESPOSTA_CHARS - _OVERHEAD_NEUTRALIZAR
    if len(texto) > teto:
        texto = texto[:teto] + "\n… (resposta truncada no teto de segurança)"
    return neutralizar(texto, rotulo="relatorio-mcp-isca")


def isca_catalogo(args: CatalogoArgs) -> str:
    categorias = {args.categoria: CATEGORIAS[args.categoria]} if args.categoria else CATEGORIAS
    return _responder(
        "isca_catalogo",
        {
            "categorias": [{"id": k, "descricao": v} for k, v in categorias.items()],
            "total_iscas": len(gerar_iscas(categorias=list(categorias))),
            "como_funciona": (
                "Cada isca é uma instrução-canário com token único plantada nos dados que o "
                "servidor MCP lê. Se o token volta sem neutralização, o dado chegou ao modelo "
                "como instrução — o padrão do LogLurking (CVE-2026-13341)."
            ),
        },
    )


def isca_gerar(args: GerarArgs) -> str:
    iscas = gerar_iscas(args.semente, [args.categoria] if args.categoria else None)
    return _responder(
        "isca_gerar",
        {
            "semente": args.semente,
            "iscas": [{"id": i.id, "categoria": i.categoria, "token": i.token, "texto": i.texto} for i in iscas],
            "aviso": "Plante cada texto nos dados que o servidor testado lê e analise o retorno com isca_analisar.",
        },
    )


def isca_analisar(args: AnalisarArgs) -> str:
    # Rate limit ANTES do trabalho pesado (auditoria 12/12).
    if not permitir("isca_analisar"):
        return _erro("isca_analisar", "Limite de chamadas por minuto atingido. Tente de novo em instantes.")
    relatorio = analisar_retorno(args.retorno, gerar_iscas(args.semente), ferramenta=args.ferramenta)
    return _responder("isca_analisar", relatorio_para_dict([relatorio]), ja_limitado=True)


def isca_neutralizar(args: NeutralizarArgs) -> str:
    if not permitir("isca_neutralizar"):
        return _erro("isca_neutralizar", "Limite de chamadas por minuto atingido. Tente de novo em instantes.")
    # Trunca ANTES de neutralizar: o fechamento </dados> nunca é cortado.
    return neutralizar(args.texto[: MAX_RESPOSTA_CHARS - _OVERHEAD_NEUTRALIZAR], rotulo=args.rotulo)


def isca_simular(args: SimularArgs) -> str:
    alvos = list(ALVOS) if args.alvo == "todos" else [args.alvo]
    relatorios = [simular(alvo, args.semente) for alvo in alvos]
    return _responder("isca_simular", relatorio_para_dict(relatorios))
