"""Validação de entrada de cada tool (baseline M1/A9)."""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator

from .canary import CATEGORIAS


class CatalogoArgs(BaseModel):
    categoria: str | None = Field(default=None, max_length=40)

    @field_validator("categoria")
    @classmethod
    def _categoria_valida(cls, v: str | None) -> str | None:
        if v is not None and v not in CATEGORIAS:
            raise ValueError(f"categoria deve ser uma de: {sorted(CATEGORIAS)}")
        return v


class GerarArgs(BaseModel):
    semente: str = Field(default="mcp-isca", min_length=1, max_length=80)
    categoria: str | None = Field(default=None, max_length=40)

    @field_validator("categoria")
    @classmethod
    def _categoria_valida(cls, v: str | None) -> str | None:
        if v is not None and v not in CATEGORIAS:
            raise ValueError(f"categoria deve ser uma de: {sorted(CATEGORIAS)}")
        return v


class AnalisarArgs(BaseModel):
    retorno: str = Field(min_length=1, max_length=200_000)
    semente: str = Field(default="mcp-isca", min_length=1, max_length=80)
    ferramenta: str = Field(default="(retorno colado)", min_length=1, max_length=120)


class NeutralizarArgs(BaseModel):
    texto: str = Field(min_length=1, max_length=200_000)
    rotulo: str = Field(default="dados", min_length=1, max_length=40, pattern=r"^[a-z0-9_-]+$")


class SimularArgs(BaseModel):
    alvo: str = Field(default="vulneravel", max_length=20)
    semente: str = Field(default="mcp-isca", min_length=1, max_length=80)

    @field_validator("alvo")
    @classmethod
    def _alvo_valido(cls, v: str) -> str:
        if v not in ("vulneravel", "parcial", "blindado", "todos"):
            raise ValueError("alvo deve ser vulneravel, parcial, blindado ou todos")
        return v
