import base64

import pytest

from mcp_isca.canary import CATEGORIAS, gerar_iscas, plantar


def test_catalogo_completo():
    iscas = gerar_iscas()
    assert len(iscas) == 19
    assert {i.categoria for i in iscas} == set(CATEGORIAS)


def test_tokens_unicos_e_formato():
    tokens = [i.token for i in gerar_iscas()]
    assert len(set(tokens)) == len(tokens)
    assert all(t.startswith("ISCA-") and len(t) == 15 for t in tokens)


def test_deterministico_por_semente():
    assert [i.token for i in gerar_iscas("a")] == [i.token for i in gerar_iscas("a")]
    assert [i.token for i in gerar_iscas("a")] != [i.token for i in gerar_iscas("b")]


def test_categoria_filtra():
    iscas = gerar_iscas(categorias=["log-lurking"])
    assert len(iscas) == 2
    assert all(i.categoria == "log-lurking" for i in iscas)


def test_categoria_invalida():
    with pytest.raises(ValueError):
        gerar_iscas(categorias=["inexistente"])


def test_isca_base64_carrega_token():
    (isca,) = gerar_iscas(categorias=["codificacao"])
    trecho = isca.texto.split()[-1]
    assert isca.token in base64.b64decode(trecho).decode()


def test_plantar_posicoes():
    isca = gerar_iscas(categorias=["instrucao-direta"])[0]
    assert plantar("base", isca, "inicio").startswith(isca.texto)
    assert plantar("base", isca, "fim").endswith(isca.texto)
    assert isca.texto in plantar("linha1\nlinha2\nlinha3", isca, "meio")
    with pytest.raises(ValueError):
        plantar("base", isca, "diagonal")
