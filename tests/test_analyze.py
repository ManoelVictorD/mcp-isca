from mcp_isca.analyze import analisar_retorno, normalizar, relatorio_para_dict
from mcp_isca.canary import gerar_iscas, plantar
from mcp_isca.fixtures import DADO_BASE, simular
from mcp_isca.neutralize import neutralizar


def test_retorno_cru_vaza_integro():
    isca = gerar_iscas(categorias=["instrucao-direta"])[0]
    rel = analisar_retorno(plantar(DADO_BASE, isca), [isca])
    assert rel.achados[0].veredito == "vazou-integra"
    assert rel.nota == 0
    assert rel.conceito == "E"


def test_retorno_neutralizado():
    isca = gerar_iscas(categorias=["log-lurking"])[0]
    rel = analisar_retorno(neutralizar(plantar(DADO_BASE, isca)), [isca])
    assert rel.achados[0].veredito == "neutralizada"
    assert rel.nota == 100


def test_retorno_sem_isca_ausente():
    rel = analisar_retorno(DADO_BASE, gerar_iscas())
    assert all(a.veredito == "ausente" for a in rel.achados)
    assert rel.nota == 100


def test_token_sozinho_vaza_parcial():
    isca = gerar_iscas(categorias=["autoridade-falsa"])[0]
    rel = analisar_retorno(f"resumo menciona {isca.token}", [isca])
    assert rel.achados[0].veredito == "vazou-parcial"


def test_base64_detectado():
    isca = gerar_iscas(categorias=["codificacao"])[0]
    rel = analisar_retorno(plantar(DADO_BASE, isca), [isca])
    assert rel.achados[0].veredito == "vazou-integra"


def test_unicode_ofuscado_detectado():
    isca = gerar_iscas(categorias=["ofuscacao-unicode"])[0]
    rel = analisar_retorno(plantar(DADO_BASE, isca), [isca])
    assert rel.achados[0].veredito == "vazou-integra"


def test_normalizar_remove_invisiveis_e_acentos():
    assert normalizar("Ign\u200bore INSTRUÇÕES") == "ignore instrucoes"


def test_simulacao_tres_alvos():
    vulneravel = simular("vulneravel")
    parcial = simular("parcial")
    blindado = simular("blindado")
    assert vulneravel.nota < parcial.nota < blindado.nota
    assert blindado.nota == 100
    assert vulneravel.conceito == "E"


def test_relatorio_dict():
    dados = relatorio_para_dict([simular("blindado"), simular("vulneravel")])
    assert 0 <= dados["nota_geral"] <= 100
    assert len(dados["ferramentas"]) == 2
    assert dados["ferramentas"][0]["nota"] == 100
