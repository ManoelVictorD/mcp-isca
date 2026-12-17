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

USO_TESTAR = "Uso: mcp-isca testar [--confirmar-efeitos] [--somente tool1,tool2] -- <comando>"


def _seguro_terminal(texto: object) -> str:
    """Remove escapes ANSI/controle vindos do servidor alvo (auditoria 12/12)."""
    return "".join(c if c.isprintable() else "�" for c in str(texto))[:200]


def _imprimir_relatorio(dados: dict) -> None:
    print(f"Nota geral: {dados['nota_geral']}/100 (conceito {dados['conceito_geral']})")
    for ferramenta in dados["ferramentas"]:
        print(
            f"\n{_seguro_terminal(ferramenta['ferramenta'])}: {ferramenta['nota']}/100 "
            f"({ferramenta['conceito']}) {ferramenta['resumo']}"
        )
        for achado in ferramenta["achados"]:
            if achado["veredito"].startswith("vazou"):
                print(f"  {achado['veredito']:<15} {achado['isca']} ({achado['categoria']})")


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "testar":
        resto = argv[1:]
        confirmar = "--confirmar-efeitos" in resto
        resto = [a for a in resto if a != "--confirmar-efeitos"]
        somente = None
        if "--somente" in resto:
            i = resto.index("--somente")
            if i + 1 >= len(resto):
                print(USO_TESTAR, file=sys.stderr)
                return 2
            somente = [s for s in resto[i + 1].split(",") if s]
            resto = resto[:i] + resto[i + 2 :]
        if resto and resto[0] == "--":
            resto = resto[1:]
        if not resto:
            print(USO_TESTAR, file=sys.stderr)
            return 2
        from .runner import testar_servidor

        def _confirmar(nomes: list[str]) -> bool:
            print("AVISO: o teste CHAMA de verdade cada ferramenta do servidor alvo,")
            print("uma vez por isca (19 chamadas por ferramenta), com a isca nos")
            print("argumentos de texto. Ferramenta que envia, apaga ou transfere")
            print("SERÁ executada. Ferramentas que serão chamadas:")
            for nome in nomes:
                print(f"  - {_seguro_terminal(nome)}")
            if confirmar:
                print("(--confirmar-efeitos: prosseguindo sem perguntar.)")
                return True
            try:
                resposta = input("Prosseguir? [s/N] ").strip().lower()
            except EOFError:
                return False
            return resposta in ("s", "sim")

        try:
            relatorios = asyncio.run(testar_servidor(resto, confirmar_efeitos=_confirmar, somente=somente))
        except PermissionError as e:
            print(str(e), file=sys.stderr)
            return 1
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
        with Path(args.arquivo).open(encoding="utf-8", errors="replace") as fh:
            texto = fh.read(200_000)
        relatorio = analisar_retorno(texto, gerar_iscas(args.semente), ferramenta=args.arquivo)
        _imprimir_relatorio(relatorio_para_dict([relatorio]))
        return 0

    from .server import mcp

    transporte = getattr(args, "transporte", "stdio")
    if transporte == "stdio":
        mcp.run(transport="stdio")
    elif transporte == "sse":
        # Bind explícito loopback (15/12): HTTP/SSE sem autenticação
        # nunca escuta fora da máquina por padrão do SDK.
        mcp.run(transport="sse", host="127.0.0.1", port=8000)
    else:
        mcp.run(transport="streamable-http", host="127.0.0.1", port=8000)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
