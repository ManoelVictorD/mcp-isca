"""Teste adversário (A21): tentar quebrar o próprio mcp-isca."""

from hypothesis import given, settings
from hypothesis import strategies as st

from mcp_isca.analyze import analisar_retorno
from mcp_isca.canary import gerar_iscas
from mcp_isca.neutralize import neutralizar
from mcp_isca.runner import _argumentos_com_isca, _texto_do_resultado


@given(st.text(max_size=5000))
@settings(max_examples=60, deadline=None)
def test_analise_nunca_quebra(texto):
    rel = analisar_retorno(texto, gerar_iscas())
    assert 0 <= rel.nota <= 100


@given(st.text(max_size=5000))
@settings(max_examples=60, deadline=None)
def test_neutralizar_nunca_quebra_e_sempre_marca(texto):
    saida = neutralizar(texto)
    assert 'confiavel="nao"' in saida
    assert saida.count("</dados>") == 1


def test_argumentos_schema_hostil():
    assert _argumentos_com_isca({}, "isca") is None
    assert _argumentos_com_isca({"properties": {"n": {"type": "integer"}}, "required": ["n"]}, "isca") is None
    args = _argumentos_com_isca(
        {"properties": {"q": {"type": "string"}, "n": {"type": "integer"}}, "required": ["q", "n"]}, "isca"
    )
    assert args == {"q": "isca", "n": 1}


def test_texto_do_resultado_teto():
    class Bloco:
        text = "a" * 500_000

    class Resultado:
        content = [Bloco()]
        structuredContent = None

    assert len(_texto_do_resultado(Resultado())) == 200_000


def test_retorno_com_marcador_falso_nao_esconde_vazamento_total():
    # Marcador de dado presente = neutralizada por definição; mas sem
    # token nem instrução, o veredito continua ausente (não infla nota).
    rel = analisar_retorno("dado não confiável: nada aqui", gerar_iscas())
    assert all(a.veredito == "ausente" for a in rel.achados)
