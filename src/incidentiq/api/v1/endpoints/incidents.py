from fastapi import APIRouter, Depends, HTTPException, status
from incidentiq.api.dependencies import get_incident_service
from incidentiq.schemas.incident import Incident, IncidentCreate
from incidentiq.services.incident_service import IncidentService


router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"],
)


@router.post(
    "",
    response_model=Incident,
    status_code=status.HTTP_201_CREATED,
)
def create_incident(
    payload: IncidentCreate,
    service: IncidentService = Depends(get_incident_service),
) -> Incident:

    return service.create_incident(payload)


@router.get("", response_model=list[Incident])
def list_incidents(
    service: IncidentService = Depends(get_incident_service),
) -> list[Incident]:

    return service.list_incidents()


@router.get("/{incident_id}", response_model=Incident)
def get_incident(
    incident_id: str,
    service: IncidentService = Depends(get_incident_service),
) -> Incident:

    incident = service.get_incident(incident_id)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    return incident