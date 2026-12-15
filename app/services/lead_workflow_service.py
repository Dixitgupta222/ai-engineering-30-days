
from sqlalchemy.orm import Session

from app.services.approval_service import (
    create_approval_service,
)


def process_lead_workflow(
    db: Session,
    lead_id: int,
    priority: str,
) -> dict:

    if priority == "high":
        approval = create_approval_service(
            db=db,
            lead_id=lead_id,
            action="priority_lead_follow_up",
        )

        return {
            "workflow": "approval_required",
            "approval_id": approval.id,
            "status": approval.status,
        }

    elif priority == "medium":
        return {
            "workflow": "normal_follow_up",
            "status": "scheduled",
        }

    else:
        return {
            "workflow": "nurture",
            "status": "pending",
        }
