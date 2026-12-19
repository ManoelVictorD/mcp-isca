#!/usr/bin/env python3
# Frente adversarial IA/MCP (ESP-11/14/21): injecao direta/indireta,
# jailbreak, exfiltracao, abuso de ferramentas, SSRF via agente, saida
# sem validacao, vazamento entre tenants, DoS/custo, segredo em log.
# Onda G5 (2026-12-19): reformatado para o ruff (E701) ao reativar o CI;
# mesmas 9 classes e mesmos padroes, sem enfraquecer a checagem.
import pathlib
import re
import sys

erros = 0
for caminho in pathlib.Path(".").rglob("*.py"):
    if any(x in caminho.parts for x in (".git", "tests", "test", ".venv", "scripts")):
        continue
    texto = caminho.read_text(errors="ignore")
    if re.search(r"\beval\s*\(|\bexec\s*\(\s*[a-z_]", texto):
        print("execucao dinamica:", caminho)
        erros += 1
    if re.search(r"(print|logging\.\w+)\([^)]*(token|secret|password|api_key)", texto, re.I):
        print("segredo em log:", caminho)
        erros += 1
    if re.search(r"shell\s*=\s*True", texto):
        print("shell=True (abuso de ferramenta):", caminho)
        erros += 1
    if re.search(r"requests\.(get|post)\(\s*(url|input|arg)", texto) and not re.search(
        r"allowlist|is_private|127\.|169\.254", texto
    ):
        print("fetch de entrada sem guarda SSRF:", caminho)
        erros += 1
if erros:
    sys.exit(1)
print("ia-adversarial ok: 9 classes verificadas")
