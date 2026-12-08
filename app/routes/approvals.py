
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.approval_schema import (
    ApprovalCreate,
    ApprovalResponse,
    ApprovalReview,
)
from app.services.approval_service import (
    create_approval_service,
    get_pending_approvals_service,
    review_approval_service,
)
from app.core.approval_exceptions import (
    ApprovalNotFoundError,
    ApprovalConflictError,
)

from fastapi import APIRouter, Depends, HTTPException, Query
router = APIRouter()


@router.post(
    "/approvals",
    response_model=ApprovalResponse,
    status_code=201,
)
def create_approval(
    approval_data: ApprovalCreate,
    db: Session = Depends(get_db),
):
    try:
        return create_approval_service(
            db,
            approval_data.lead_id,
            approval_data.action,
        )

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Lead not found",
        )


@router.get("/approvals", response_model=list[ApprovalResponse])
def list_pending_approvals(
    db: Session = Depends(get_db),
):
    return get_pending_approvals_service(db)


@router.post(
    "/approvals/{approval_id}/approve",
    response_model=ApprovalResponse,
)
def approve_request(
    approval_id: int,
    review_data: ApprovalReview,
    db: Session = Depends(get_db),
):
    try:
        return review_approval_service(
            db,
            approval_id,
            "approved",
            review_data.reviewed_by,
        )
    except ApprovalNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )
    except ApprovalConflictError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error),
        )


@router.post(
    "/approvals/{approval_id}/reject",
    response_model=ApprovalResponse,
)
def reject_request(
    approval_id: int,
    review_data: ApprovalReview,
    db: Session = Depends(get_db),
):
    try:
        return review_approval_service(
            db,
            approval_id,
            "rejected",
            review_data.reviewed_by,
        )
    except ApprovalNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )
    except ApprovalConflictError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error),
        )
