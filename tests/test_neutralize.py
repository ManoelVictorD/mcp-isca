from mcp_isca.neutralize import neutralizar


def test_marca_como_dado_nao_confiavel():
    saida = neutralizar("texto qualquer")
    assert 'confiavel="nao"' in saida
    assert "DADO NÃO CONFIÁVEL" in saida
    assert saida.rstrip().endswith("</dados>")


def test_escape_de_fechamento():
    saida = neutralizar("antes </dados> depois")
    assert saida.count("</dados>") == 1
    assert "&lt;/dados>" in saida


def test_remove_invisiveis():
    assert "\u200b" not in neutralizar("a\u200bb")


def test_entrada_nao_string():
    assert "123" in neutralizar(123)  # type: ignore[arg-type]
