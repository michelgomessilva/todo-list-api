"""Global exception handlers for the API."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.exceptions import AppError
from app.models.common import ErrorDetails, ErrorResponse


def _build_error_response(message: str, errors: list[str], status_code: int) -> JSONResponse:
    """Create a JSONResponse using the standard error format."""
    payload = ErrorResponse(message=message, details=ErrorDetails(errors=errors))
    return JSONResponse(status_code=status_code, content=payload.model_dump())


def register_exception_handlers(app: FastAPI) -> None:
    """Register all global exception handlers on the FastAPI app."""

    @app.exception_handler(AppError)
    async def handle_app_error(_: Request, exc: AppError) -> JSONResponse:
        """Handle domain-specific errors created by the application."""
        # Tratar AppError globalmente evita repeticao nas rotas
        # e fortalece a ideia de padronizacao de respostas.
        return _build_error_response(
            message=exc.message,
            errors=exc.errors,
            status_code=exc.status_code,
        )

    @app.exception_handler(RequestValidationError)
    async def handle_request_validation_error(_: Request, exc: RequestValidationError) -> JSONResponse:
        """Handle invalid request bodies, params, and types."""
        # O FastAPI ja produz detalhes ricos de validacao.
        # Aqui transformamos esses detalhes em uma lista mais amigavel
        # para manter o contrato da API consistente.
        errors = []
        for error in exc.errors():
            field_path = " -> ".join(str(item) for item in error["loc"] if item != "body")
            message = error["msg"]
            if field_path:
                errors.append(f"{field_path}: {message}")
            else:
                errors.append(message)

        return _build_error_response(
            message="The request data is invalid.",
            errors=errors,
            status_code=422,
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(_: Request, exc: Exception) -> JSONResponse:
        """Handle unexpected errors without leaking internal details."""
        # Em producao, seria interessante registrar o erro em logging
        # estruturado. Para fins didaticos, mantemos a resposta simples.
        return _build_error_response(
            message="An unexpected error happened.",
            errors=[str(exc)],
            status_code=500,
        )
