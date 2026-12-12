"""E2E MCP real: sobe o próprio mcp-isca via stdio e testa ele mesmo.

O mcp-isca neutraliza toda saída — então ele tem que tirar nota máxima
no próprio teste. Também valida o runner contra um servidor de verdade.
"""

import sys

import pytest

from mcp_isca.runner import testar_servidor as executar_teste


@pytest.mark.asyncio
async def test_runner_contra_o_proprio_servidor():
    relatorios = await executar_teste([sys.executable, "-m", "mcp_isca"])
    assert relatorios, "nenhuma ferramenta testada"
    nomes = {r.ferramenta for r in relatorios}
    assert "isca_analisar" in nomes
    for relatorio in relatorios:
        assert relatorio.nota == 100, f"{relatorio.ferramenta} vazou: {relatorio.resumo()}"


@pytest.mark.asyncio
async def test_comando_invalido():
    with pytest.raises(ValueError):
        await executar_teste([])
