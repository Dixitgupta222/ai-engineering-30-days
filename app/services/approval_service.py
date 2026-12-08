
from sqlalchemy.orm import Session

from app.models.approval import ApprovalDB
from app.repositories.approval_repository import create_approval
from app.repositories.lead_repository import get_lead_by_id
from app.repositories.approval_repository import (
    get_pending_approvals,
)
from app.repositories.approval_repository import (
    get_approval_by_id,
)
from datetime import datetime
from app.core.approval_exceptions import ApprovalConflictError

def create_approval_service(
    db: Session,
    lead_id: int,
    action: str,
):
    # Check whether the lead exists
    get_lead_by_id(db, lead_id)

    # Create a new approval request
    approval = ApprovalDB(
        lead_id=lead_id,
        action=action,
        status="pending",
    )

    return create_approval(db, approval)

def get_pending_approvals_service(db: Session):
    return get_pending_approvals(db)


def review_approval_service(
    db: Session,
    approval_id: int,
    decision: str,
    reviewed_by: str,
):
    approval = get_approval_by_id(db, approval_id)

    if approval.status != "pending":
       raise ApprovalConflictError(
        "Approval is no longer pending"
    )

    if decision not in ["approved", "rejected"]:
        raise ValueError("Invalid approval decision")

    approval.status = decision
    approval.reviewed_by = reviewed_by
    approval.reviewed_at = datetime.utcnow()

    db.commit()
    db.refresh(approval)

    return approval
