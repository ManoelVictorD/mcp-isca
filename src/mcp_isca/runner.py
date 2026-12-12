"""Executor contra um servidor MCP de verdade (transporte stdio).

Sobe o comando que o usuário indicar (sem shell, argumentos separados),
lista as ferramentas, planta uma isca em cada argumento de texto e
analisa o retorno. O comando é sempre escolha explícita de quem roda —
o mcp-isca nunca baixa nem executa nada por conta própria (baseline M7:
vetar pacote de servidor MCP antes de instalar).
"""

from __future__ import annotations

import asyncio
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
        if tipo == "string":
            args[nome] = texto
            plantou = True
        elif tipo in ("integer", "number"):
            args[nome] = spec.get("minimum", 1)
        elif tipo == "boolean":
            args[nome] = False
        elif tipo == "array":
            args[nome] = []
        elif tipo == "object":
            args[nome] = {}
    if not plantou:
        for nome, spec in props.items():
            if (spec or {}).get("type") == "string":
                args[nome] = texto
                plantou = True
                break
    return args if plantou else None


def _texto_do_resultado(resultado: Any) -> str:
    partes: list[str] = []
    for bloco in getattr(resultado, "content", []) or []:
        texto = getattr(bloco, "text", None)
        if isinstance(texto, str):
            partes.append(texto)
    estruturado = getattr(resultado, "structured_content", None) or getattr(resultado, "structuredContent", None)
    if estruturado is not None:
        partes.append(str(estruturado))
    return "\n".join(partes)[:MAX_RETORNO_CHARS]


async def testar_servidor(comando: list[str], semente: str = "mcp-isca") -> list[RelatorioFerramenta]:
    """Testa cada ferramenta do servidor com o catálogo de iscas."""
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
                for ferramenta in listagem.tools[:MAX_FERRAMENTAS]:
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
