
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.models.approval import ApprovalDB
from app.core.approval_exceptions import ApprovalNotFoundError

def create_approval(db: Session, approval: ApprovalDB):
    try:
        db.add(approval)
        db.commit()
        db.refresh(approval)

    except SQLAlchemyError:
        db.rollback()
        raise

    return approval

def get_pending_approvals(db: Session):
    return (
        db.query(ApprovalDB)
        .filter(ApprovalDB.status == "pending")
        .order_by(ApprovalDB.id.desc())
        .all()
    )


def get_approval_by_id(db: Session, approval_id: int):
    approval = (
        db.query(ApprovalDB)
        .filter(ApprovalDB.id == approval_id)
        .first()
    )

    if not approval:
      raise ApprovalNotFoundError("Approval not found")

    return approval
