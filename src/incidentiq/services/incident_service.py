from incidentiq.repositories.base import IncidentRepository
from incidentiq.schemas.incident import Incident, IncidentCreate


class IncidentService:

    def __init__(
        self,
        repository: IncidentRepository,
    ) -> None:

        self.repository = repository

    def create_incident(
        self,
        payload: IncidentCreate,
    ) -> Incident:

        incident = Incident(**payload.model_dump())

        return self.repository.create(incident)

    def get_incident(
        self,
        incident_id: str,
    ) -> Incident | None:

        return self.repository.get(incident_id)

    def list_incidents(self) -> list[Incident]:

        return self.repository.list_all()