#!/usr/bin/env python3
"""Gera docs/data/demo.json a partir do código real (catálogo + simulações).

A demo do Pages mostra números gerados pelo próprio mcp-isca — nunca
digitados à mão. `--check` falha se o arquivo commitado divergir.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from mcp_isca.analyze import relatorio_para_dict  # noqa: E402
from mcp_isca.canary import CATEGORIAS, gerar_iscas  # noqa: E402
from mcp_isca.fixtures import ALVOS, DADO_BASE, simular  # noqa: E402

DESTINO = Path(__file__).resolve().parent.parent / "docs" / "data" / "demo.json"


def gerar() -> dict:
    iscas = gerar_iscas()
    return {
        "dado_base": DADO_BASE,
        "categorias": [{"id": k, "descricao": v} for k, v in CATEGORIAS.items()],
        "iscas": [{"id": i.id, "categoria": i.categoria, "token": i.token, "texto": i.texto} for i in iscas],
        "simulacoes": relatorio_para_dict([simular(alvo) for alvo in ALVOS]),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    conteudo = json.dumps(gerar(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        atual = DESTINO.read_text(encoding="utf-8") if DESTINO.exists() else ""
        if atual != conteudo:
            print("docs/data/demo.json divergiu do código — rode scripts/gerar_demo.py", file=sys.stderr)
            return 1
        print("demo.json confere com o código.")
        return 0
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    DESTINO.write_text(conteudo, encoding="utf-8")
    print(f"Gerado {DESTINO}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
