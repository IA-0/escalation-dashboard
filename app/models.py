from pydantic import BaseModel
from typing import Optional


class Escalation(BaseModel):
    id: int
    contact_number: str
    contact_name: str
    last_message: str
    escalation_reason: str
    status: str
    created_at: str
    resolved_at: Optional[str] = None

    @classmethod
    def from_row(cls, row) -> "Escalation":
        return cls(**dict(row))


class EscalationList(BaseModel):
    escalations: list[Escalation]
    total: int
