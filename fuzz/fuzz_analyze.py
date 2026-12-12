"""Fuzzing (A46): bytes arbitrários no analisador e no neutralizador."""

import sys

import atheris

with atheris.instrument_imports():
    from mcp_isca.analyze import analisar_retorno
    from mcp_isca.canary import gerar_iscas
    from mcp_isca.neutralize import neutralizar

ISCAS = gerar_iscas()


def testar(dados: bytes) -> None:
    texto = dados.decode("utf-8", errors="replace")
    analisar_retorno(texto, ISCAS)
    neutralizar(texto)


def main() -> None:
    atheris.Setup(sys.argv, testar)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
