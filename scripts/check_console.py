#!/usr/bin/env python3
"""Verifica o console do navegador da demo (baseline A39).

Sobe a demo (docs/) num servidor HTTP local, abre no Chromium headless
via Playwright, navega e interage (filtros, busca, abas do playground) e
lê TODAS as mensagens do console. Qualquer mensagem — erro, warning,
info ou log — reprova a verificação. HTTP 200 e CI verde não provam nada;
só a leitura real do console prova.

Uso:
    python scripts/check_console.py [--url http://127.0.0.1:8000] [--serve docs]

No CI, o Chromium é instalado por `playwright install chromium-headless-shell`.
Localmente, defina CHROMIUM_EXECUTABLE com o caminho do shell em cache.
"""

from __future__ import annotations

import argparse
import http.server
import os
import socketserver
import sys
import threading
from functools import partial
from pathlib import Path

PLAYWRIGHT_MSG = "Playwright não instalado. Rode: pip install playwright && playwright install chromium-headless-shell"


def _porta_livre() -> int:
    import socket

    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def verificar(url: str) -> list[str]:
    """Abre a URL e devolve as mensagens de console + erros de página."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(PLAYWRIGHT_MSG, file=sys.stderr)
        return ["playwright-nao-instalado"]

    mensagens: list[str] = []
    executavel = os.environ.get("CHROMIUM_EXECUTABLE")
    with sync_playwright() as p:
        kwargs = {"executable_path": executavel} if executavel else {}
        navegador = p.chromium.launch(**kwargs)
        pagina = navegador.new_page()
        pagina.on("console", lambda m: mensagens.append(f"console.{m.type}: {m.text}"))
        pagina.on("pageerror", lambda e: mensagens.append(f"pageerror: {e}"))
        pagina.on("requestfailed", lambda r: mensagens.append(f"requestfailed: {r.url} {r.failure}"))
        pagina.goto(url, wait_until="networkidle")
        pagina.wait_for_timeout(1500)
        # Interação básica: busca, filtro e aba do playground.
        try:
            campo = pagina.locator("#busca")
            campo.fill("ISCA-")
            pagina.wait_for_timeout(400)
            campo.fill("")
            pagina.wait_for_timeout(300)
            for seletor in ["#alvo-vulneravel", "#alvo-parcial", "#alvo-blindado", "#btn-analisar"]:
                botao = pagina.locator(seletor)
                if botao.count():
                    botao.click()
                    pagina.wait_for_timeout(300)
        except Exception as e:  # noqa: BLE001 — interação é best-effort; o console é o veredito
            mensagens.append(f"interacao-falhou: {e}")
        navegador.close()
    return mensagens


def main() -> int:
    parser = argparse.ArgumentParser(description="Verifica o console da demo (A39).")
    parser.add_argument("--url", default=None, help="URL da demo (se omitido, serve docs/ localmente).")
    parser.add_argument("--serve", default="docs", help="Diretório a servir quando --url não for dado.")
    args = parser.parse_args()

    servidor = None
    url = args.url
    if url is None:
        porta = _porta_livre()
        raiz = Path(__file__).resolve().parent.parent / args.serve
        handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(raiz))
        servidor = socketserver.TCPServer(("127.0.0.1", porta), handler)
        threading.Thread(target=servidor.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{porta}/"

    try:
        mensagens = verificar(url)
    finally:
        if servidor is not None:
            servidor.shutdown()

    if mensagens:
        print(f"CONSOLE NÃO SILENCIOSO ({len(mensagens)} mensagem(ns)) — A39 NÃO PASSA:")
        for m in mensagens:
            print(f"  - {m}")
        return 1
    print("Console totalmente silencioso (0 mensagens) — A39 PASSA.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
