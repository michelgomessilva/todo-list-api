"""Shared response models used across the API."""

from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """Standard success response wrapper."""

    # Este modelo existe para padronizar o formato de sucesso.
    # Quando todos os endpoints respondem com a mesma estrutura,
    # o frontend e os alunos encontram menos surpresas.
    success: bool = Field(default=True, description="Indicates whether the request succeeded.")
    message: str = Field(description="Human-friendly message that explains the result.")
    data: T = Field(description="Payload returned by the endpoint.")


class ErrorDetails(BaseModel):
    """Additional information about an API error."""

    # Este campo usa uma lista de strings para manter a resposta
    # simples de consumir e facil de explicar em sala.
    errors: list[str] = Field(default_factory=list, description="List of specific validation or domain errors.")


class ErrorResponse(BaseModel):
    """Standard error response wrapper."""

    # Este modelo espelha a ideia do ApiResponse, mas para falhas.
    # A consistencia entre sucesso e erro melhora a experiencia
    # de quem consome a API e reforca o conceito de contrato.
    success: bool = Field(default=False, description="Indicates whether the request failed.")
    message: str = Field(description="High-level explanation of what went wrong.")
    details: ErrorDetails = Field(default_factory=ErrorDetails, description="Structured error details.")
