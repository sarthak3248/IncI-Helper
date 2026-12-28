from typing import Protocol

from incidentiq.schemas.incident import Incident


class IncidentRepository(Protocol):

    def create(self, incident: Incident) -> Incident:
        ...

    def get(self, incident_id: str) -> Incident | None:
        ...

    def list_all(self) -> list[Incident]:
        ...