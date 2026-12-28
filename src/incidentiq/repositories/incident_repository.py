from threading import Lock

from incidentiq.schemas.incident import Incident


class InMemoryIncidentRepository:

    def __init__(self) -> None:
        self._incidents: dict[str, Incident] = {}
        self._lock = Lock()

    def create(self, incident: Incident) -> Incident:
        with self._lock:
            self._incidents[incident.incident_id] = incident
        return incident

    def get(self, incident_id: str) -> Incident | None:
        with self._lock:
            return self._incidents.get(incident_id)

    def list_all(self) -> list[Incident]:
        with self._lock:
            return list(self._incidents.values())