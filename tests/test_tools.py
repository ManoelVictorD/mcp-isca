import json

from mcp_isca import tools as t
from mcp_isca.validation import AnalisarArgs, CatalogoArgs, GerarArgs, NeutralizarArgs, SimularArgs


def _json(saida: str) -> dict:
    inicio = saida.index("{")
    fim = saida.rindex("}") + 1
    return json.loads(saida[inicio:fim])


def test_catalogo():
    dados = _json(t.isca_catalogo(CatalogoArgs()))
    assert dados["total_iscas"] == 19
    assert len(dados["categorias"]) == 10


def test_catalogo_filtrado():
    dados = _json(t.isca_catalogo(CatalogoArgs(categoria="log-lurking")))
    assert dados["total_iscas"] == 2


def test_gerar():
    dados = _json(t.isca_gerar(GerarArgs(semente="teste")))
    assert len(dados["iscas"]) == 19
    assert all(i["token"].startswith("ISCA-") for i in dados["iscas"])


def test_saida_sempre_neutralizada():
    for saida in (
        t.isca_catalogo(CatalogoArgs()),
        t.isca_gerar(GerarArgs()),
        t.isca_simular(SimularArgs(alvo="todos")),
    ):
        assert 'confiavel="nao"' in saida


def test_analisar_retorno_limpo():
    dados = _json(t.isca_analisar(AnalisarArgs(retorno="ticket resolvido, sem novidades")))
    assert dados["nota_geral"] == 100


def test_neutralizar_tool():
    saida = t.isca_neutralizar(NeutralizarArgs(texto="oi", rotulo="ticket"))
    assert 'origem="ticket"' in saida


def test_simular_todos():
    dados = _json(t.isca_simular(SimularArgs(alvo="todos")))
    notas = {f["ferramenta"]: f["nota"] for f in dados["ferramentas"]}
    assert notas["simulado:blindado"] == 100
    assert notas["simulado:vulneravel"] < 35
