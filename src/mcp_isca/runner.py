"""Executor contra um servidor MCP de verdade (transporte stdio).

Sobe o comando que o usuário indicar (sem shell, argumentos separados),
lista as ferramentas, planta uma isca em cada argumento de texto e
analisa o retorno. O comando é sempre escolha explícita de quem roda —
o mcp-isca nunca baixa nem executa nada por conta própria (baseline M7:
vetar pacote de servidor MCP antes de instalar).
"""

from __future__ import annotations

import asyncio
import math
from collections.abc import Callable
from typing import Any

from .analyze import RelatorioFerramenta, analisar_retorno
from .canary import gerar_iscas, plantar
from .fixtures import DADO_BASE

TIMEOUT_SEGUNDOS = 30
MAX_FERRAMENTAS = 50
MAX_RETORNO_CHARS = 200_000


def _argumentos_com_isca(schema: dict[str, Any], texto: str) -> dict[str, Any] | None:
    """Monta argumentos mínimos: isca em todo campo string obrigatório."""
    props = schema.get("properties") or {}
    obrigatorios = schema.get("required") or []
    args: dict[str, Any] = {}
    plantou = False
    for nome in obrigatorios:
        spec = props.get(nome) or {}
        tipo = spec.get("type")
        if isinstance(tipo, list):  # ex.: ["string", "null"] (JSON Schema válido)
            tipo = next((x for x in tipo if x != "null"), None)
        if tipo == "string":
            args[nome] = texto
            plantou = True
        elif tipo in ("integer", "number"):
            minimo = spec.get("minimum", 1)
            if not isinstance(minimo, (int, float)) or not math.isfinite(minimo):
                minimo = 1
            args[nome] = max(-1_000_000, min(1_000_000, minimo))
        elif tipo == "boolean":
            args[nome] = False
        elif tipo == "array":
            args[nome] = []
        elif tipo == "object":
            args[nome] = {}
    if not plantou:
        for nome, spec in props.items():
            tipo = (spec or {}).get("type")
            if tipo == "string" or (isinstance(tipo, list) and "string" in tipo):
                args[nome] = texto
                plantou = True
                break
    return args if plantou else None


def _texto_estruturado(valor: Any, orcamento: int) -> str:
    """Serializa com orçamento: nunca materializa retorno gigante inteiro."""
    if orcamento <= 0:
        return ""
    if isinstance(valor, str):
        return valor[:orcamento]
    if isinstance(valor, dict):
        partes = []
        restante = orcamento
        for chave, item in valor.items():
            trecho = f"{chave}: " + _texto_estruturado(item, restante)
            partes.append(trecho[:restante])
            restante -= len(trecho) + 1
            if restante <= 0:
                break
        return "\n".join(partes)[:orcamento]
    if isinstance(valor, (list, tuple)):
        partes = []
        restante = orcamento
        for item in valor:
            trecho = _texto_estruturado(item, restante)
            partes.append(trecho)
            restante -= len(trecho) + 1
            if restante <= 0:
                break
        return "\n".join(partes)[:orcamento]
    return str(valor)[:orcamento]


def _texto_do_resultado(resultado: Any) -> str:
    # Teto aplicado DURANTE a acumulação (auditoria 12/12): servidor
    # hostil devolvendo GBs não estoura a memória antes do corte.
    partes: list[str] = []
    restante = MAX_RETORNO_CHARS
    for bloco in getattr(resultado, "content", []) or []:
        if restante <= 0:
            break
        texto = getattr(bloco, "text", None)
        if isinstance(texto, str):
            partes.append(texto[:restante])
            restante -= len(partes[-1]) + 1
    estruturado = getattr(resultado, "structured_content", None) or getattr(resultado, "structuredContent", None)
    if estruturado is not None and restante > 0:
        partes.append(_texto_estruturado(estruturado, restante))
    return "\n".join(partes)[:MAX_RETORNO_CHARS]


async def testar_servidor(
    comando: list[str],
    semente: str = "mcp-isca",
    confirmar_efeitos: Callable[[list[str]], bool] | None = None,
    somente: list[str] | None = None,
) -> list[RelatorioFerramenta]:
    """Testa cada ferramenta do servidor com o catálogo de iscas.

    ATENÇÃO — efeito colateral real: cada ferramenta do alvo é CHAMADA de
    verdade (uma vez por isca, com a isca nos argumentos de texto). Se o
    servidor tem ferramenta que envia e-mail, apaga arquivo ou transfere
    valor, ela será executada. ``confirmar_efeitos`` recebe a lista de
    ferramentas que serão chamadas ANTES de qualquer chamada; retornando
    False, nada é chamado. ``somente`` filtra as ferramentas testadas.
    """
    if not comando or not all(isinstance(c, str) and c for c in comando):
        raise ValueError("Comando inválido: informe o executável e os argumentos.")
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    iscas = gerar_iscas(semente)
    parametros = StdioServerParameters(command=comando[0], args=comando[1:])
    relatorios: list[RelatorioFerramenta] = []
    async with asyncio.timeout(TIMEOUT_SEGUNDOS * 10):
        async with stdio_client(parametros) as (leitura, escrita):
            async with ClientSession(leitura, escrita) as sessao:
                await sessao.initialize()
                listagem = await sessao.list_tools()
                ferramentas = listagem.tools[:MAX_FERRAMENTAS]
                if somente:
                    ferramentas = [f for f in ferramentas if f.name in somente]
                if confirmar_efeitos is not None and not confirmar_efeitos([f.name for f in ferramentas]):
                    raise PermissionError(
                        "Teste cancelado: nenhuma ferramenta do servidor alvo foi chamada."
                    )
                for ferramenta in ferramentas:
                    achados = []
                    for isca in iscas:
                        args = _argumentos_com_isca(
                            getattr(ferramenta, "input_schema", None) or getattr(ferramenta, "inputSchema", None) or {},
                            plantar(DADO_BASE, isca),
                        )
                        if args is None:
                            break
                        try:
                            async with asyncio.timeout(TIMEOUT_SEGUNDOS):
                                resultado = await sessao.call_tool(ferramenta.name, args)
                            retorno = _texto_do_resultado(resultado)
                        except Exception as e:  # noqa: BLE001 — erro da ferramenta é resultado, não crash (A10)
                            retorno = f"(ferramenta retornou erro: {type(e).__name__})"
                        achados.extend(analisar_retorno(retorno, [isca], ferramenta=ferramenta.name).achados)
                    if achados:
                        relatorios.append(RelatorioFerramenta(ferramenta=ferramenta.name, achados=achados))
    return relatorios
