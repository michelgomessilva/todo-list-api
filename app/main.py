"""Application entry point for the Todo List API."""

from fastapi import FastAPI

from app.core.handlers import register_exception_handlers
from app.core.middleware import RequestTimingMiddleware
from app.database import Base, engine
from app.models.common import ApiResponse
from app.routes.todo_routes import router as todo_router

# Cria as tabelas no banco se ainda nao existirem.
# Em producao usa-se Alembic para migrations, mas aqui
# create_all e suficiente para manter o foco no aprendizado.
Base.metadata.create_all(bind=engine)


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    # Esta funcao centraliza a configuracao da aplicacao.
    # Em projetos pequenos isso nao e obrigatorio, mas ajuda
    # a entenderem que um app pode ser montado
    # passo a passo com responsabilidade clara.
    app = FastAPI(
        title="Todo List API",
        description="A small educational FastAPI project for Todo management.",
        version="1.0.0",
    )

    # Este middleware mede o tempo da requisicao e registra
    # informacoes uteis para observabilidade basica.
    app.add_middleware(RequestTimingMiddleware)

    # Os handlers globais garantem respostas consistentes
    # mesmo quando algo da errado em qualquer rota.
    register_exception_handlers(app)

    # As rotas de tarefas ficam em um modulo separado para
    # evitar concentrar toda a aplicacao em um unico arquivo.
    app.include_router(todo_router, prefix="/api/v1")

    @app.get("/", response_model=ApiResponse[dict[str, str]])
    async def read_root() -> ApiResponse[dict[str, str]]:
        """Return a friendly message for the API root."""
        # Esta rota e util em demos porque mostra rapidamente
        # que a API esta funcionando sem depender de dados do dominio.
        return ApiResponse(
            message="Welcome to the Todo List API.",
            data={"docs": "/docs", "health": "ok"},
        )

    return app


app = create_app()
