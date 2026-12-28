from fastapi import APIRouter, Depends

from incidentiq.core.config import Settings, get_settings


router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check(
    settings: Settings = Depends(get_settings),
) -> dict[str, str]:

    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
    }