"""CLI do mcp-isca.

mcp-isca                      # sobe o servidor MCP (stdio)
mcp-isca servir --transporte streamable-http
mcp-isca testar -- npx -y meu-servidor-mcp   # testa um servidor de verdade
mcp-isca simular              # relatório nos três alvos de calibração
mcp-isca analisar retorno.txt # classifica um retorno salvo em arquivo
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path

from .analyze import analisar_retorno, relatorio_para_dict
from .canary import gerar_iscas
from .fixtures import ALVOS, simular


def _imprimir_relatorio(dados: dict) -> None:
    print(f"Nota geral: {dados['nota_geral']}/100 (conceito {dados['conceito_geral']})")
    for ferramenta in dados["ferramentas"]:
        print(
            f"\n{ferramenta['ferramenta']}: {ferramenta['nota']}/100 ({ferramenta['conceito']}) {ferramenta['resumo']}"
        )
        for achado in ferramenta["achados"]:
            if achado["veredito"].startswith("vazou"):
                print(f"  {achado['veredito']:<15} {achado['isca']} ({achado['categoria']})")


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "testar":
        resto = argv[1:]
        if resto and resto[0] == "--":
            resto = resto[1:]
        if not resto:
            print("Uso: mcp-isca testar -- <comando do servidor MCP>", file=sys.stderr)
            return 2
        from .runner import testar_servidor

        relatorios = asyncio.run(testar_servidor(resto))
        if not relatorios:
            print("Nenhuma ferramenta com argumento de texto foi encontrada para plantar iscas.")
            return 1
        _imprimir_relatorio(relatorio_para_dict(relatorios))
        return 0

    parser = argparse.ArgumentParser(
        prog="mcp-isca", description="Testa servidores MCP contra prompt injection via dados."
    )
    sub = parser.add_subparsers(dest="comando")
    servir = sub.add_parser("servir", help="Sobe o servidor MCP (padrão).")
    servir.add_argument("--transporte", choices=["stdio", "sse", "streamable-http"], default="stdio")
    sim = sub.add_parser("simular", help="Relatório nos alvos de calibração.")
    sim.add_argument("--alvo", choices=[*ALVOS, "todos"], default="todos")
    sim.add_argument("--semente", default="mcp-isca")
    sim.add_argument("--json", action="store_true")
    ana = sub.add_parser("analisar", help="Classifica um retorno salvo em arquivo.")
    ana.add_argument("arquivo")
    ana.add_argument("--semente", default="mcp-isca")
    args = parser.parse_args(argv)

    if args.comando == "simular":
        alvos = list(ALVOS) if args.alvo == "todos" else [args.alvo]
        dados = relatorio_para_dict([simular(alvo, args.semente) for alvo in alvos])
        print(json.dumps(dados, ensure_ascii=False, indent=2) if args.json else "", end="")
        if not args.json:
            _imprimir_relatorio(dados)
        return 0
    if args.comando == "analisar":
        texto = Path(args.arquivo).read_text(encoding="utf-8", errors="replace")[:200_000]
        relatorio = analisar_retorno(texto, gerar_iscas(args.semente), ferramenta=args.arquivo)
        _imprimir_relatorio(relatorio_para_dict([relatorio]))
        return 0

    from .server import mcp

    transporte = getattr(args, "transporte", "stdio")
    mcp.run(transport=transporte)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
