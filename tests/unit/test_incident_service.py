from incidentiq.repositories.incident_repository import (
    InMemoryIncidentRepository,
)
from incidentiq.schemas.incident import IncidentCreate
from incidentiq.services.incident_service import IncidentService


def test_create_incident():

    repository = InMemoryIncidentRepository()
    service = IncidentService(repository)

    payload = IncidentCreate(
        title="Payment failure",
        description="Payment service is returning HTTP 500 errors.",
        service_name="payment-service",
        severity="critical",
    )

    incident = service.create_incident(payload)

    assert incident.incident_id
    assert incident.status.value == "open"
    assert incident.severity.value == "critical"


def test_get_incident():

    repository = InMemoryIncidentRepository()
    service = IncidentService(repository)

    payload = IncidentCreate(
        title="Payment failure",
        description="Payment service is returning HTTP 500 errors.",
        service_name="payment-service",
    )

    created = service.create_incident(payload)

    retrieved = service.get_incident(created.incident_id)

    assert retrieved == created


def test_missing_incident():

    repository = InMemoryIncidentRepository()
    service = IncidentService(repository)

    assert service.get_incident("missing-id") is None
