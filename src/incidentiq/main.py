from fastapi import FastAPI

from incidentiq.api.v1.router import api_router
from incidentiq.core.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=(
            "Agentic AI platform for evidence-backed "
            "incident investigation and root cause analysis."
        ),
        debug=settings.debug,
    )

    app.include_router(
        api_router,
        prefix=settings.api_v1_prefix,
    )

    @app.get("/")
    def root() -> dict[str, str]:
        return {
            "message": "Welcome to IncidentIQ",
            "documentation": "/docs",
            "version": settings.app_version,
        }

    return app


inciapp = create_app()