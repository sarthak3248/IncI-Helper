from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, Field


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class IncidentStatus(str, Enum):
    OPEN = "open"
    INVESTIGATING = "investigating"
    AWAITING_APPROVAL = "awaiting_approval"
    RESOLVED = "resolved"


class IncidentCreate(BaseModel):
    title: str = Field(min_length=5, max_length=200)
    description: str = Field(min_length=10, max_length=5000)
    service_name: str = Field(min_length=2, max_length=100)
    severity: Severity = Severity.MEDIUM


class Incident(IncidentCreate):
    incident_id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    status: IncidentStatus = IncidentStatus.OPEN

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )