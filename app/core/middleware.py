"""Custom middleware examples for the API."""

from time import perf_counter

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class RequestTimingMiddleware(BaseHTTPMiddleware):
    """Measure request processing time and log basic request information."""

    # Este middleware existe para mostrar que existe uma camada
    # executada antes e depois das rotas. Isso e muito util para
    # observabilidade, logging e metricas.
    async def dispatch(self, request: Request, call_next):
        start_time = perf_counter()
        response = await call_next(request)
        process_time = perf_counter() - start_time

        # O header permite inspecionar facilmente o tempo da requisicao
        # em ferramentas como navegador, curl ou Postman.
        response.headers["X-Process-Time"] = f"{process_time:.6f}"

        # O print e suficiente para uma sessao de mentoria porque
        # mostra o comportamento do middleware sem introduzir logging
        # avancado cedo demais.
        print(
            f"[RequestTimingMiddleware] "
            f"{request.method} {request.url.path} completed in {process_time:.6f}s"
        )

        return response
