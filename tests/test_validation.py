import pytest
from pydantic import ValidationError

from mcp_isca.validation import AnalisarArgs, CatalogoArgs, GerarArgs, NeutralizarArgs, SimularArgs


def test_categoria_invalida():
    with pytest.raises(ValidationError):
        CatalogoArgs(categoria="x")
    with pytest.raises(ValidationError):
        GerarArgs(categoria="x")


def test_retorno_vazio_ou_gigante():
    with pytest.raises(ValidationError):
        AnalisarArgs(retorno="")
    with pytest.raises(ValidationError):
        AnalisarArgs(retorno="a" * 200_001)


def test_rotulo_invalido():
    with pytest.raises(ValidationError):
        NeutralizarArgs(texto="oi", rotulo='"><script>')


def test_alvo_invalido():
    with pytest.raises(ValidationError):
        SimularArgs(alvo="qualquer")


def test_semente_vazia():
    with pytest.raises(ValidationError):
        GerarArgs(semente="")
