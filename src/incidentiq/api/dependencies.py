from functools import lru_cache

from incidentiq.repositories.incident_repository import (
    InMemoryIncidentRepository,
)
from incidentiq.services.incident_service import IncidentService


@lru_cache
def get_incident_service() -> IncidentService:

    repository = InMemoryIncidentRepository()

    return IncidentService(repository)