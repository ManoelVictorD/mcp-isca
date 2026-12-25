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


def test_limite_de_chamadas_responde_erro_nomeado(monkeypatch):
    monkeypatch.setattr(t, "permitir", lambda tool: False)
    for saida, ferramenta in (
        (t.isca_catalogo(CatalogoArgs()), "isca_catalogo"),
        (t.isca_analisar(AnalisarArgs(retorno="ticket resolvido")), "isca_analisar"),
        (t.isca_neutralizar(NeutralizarArgs(texto="oi")), "isca_neutralizar"),
    ):
        dados = json.loads(saida)
        assert dados["ferramenta"] == ferramenta
        assert "Limite de chamadas por minuto atingido" in dados["erro"]


def test_resposta_acima_do_teto_e_truncada(monkeypatch):
    monkeypatch.setattr(t, "permitir", lambda tool: True)
    saida = t._responder("isca_catalogo", {"texto": "a" * 70_000})
    assert "resposta truncada no teto de segurança" in saida
    assert len(saida) < t.MAX_RESPOSTA_CHARS
