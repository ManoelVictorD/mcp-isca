"""Regressão onda 2 (16/12/2026): família MCP idêntica — personalidade própria (isca e armadilha)."""

from pathlib import Path


def test_camada_de_personalidade_presente():
    css = (Path(__file__).resolve().parents[1] / "docs/styles.css").read_text(
        encoding="utf-8"
    )
    assert "Personalidade onda 2" in css
    assert "isca e armadilha" in css
