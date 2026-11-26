
import hmac
import os

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.lead import Lead
from app.services.lead_service import create_lead_service

router = APIRouter()

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")


@router.post("/webhooks/new-lead", status_code=status.HTTP_201_CREATED)
def receive_new_lead(
    lead: Lead,
    x_webhook_secret: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    if (
        not WEBHOOK_SECRET
        or not x_webhook_secret
        or not hmac.compare_digest(x_webhook_secret, WEBHOOK_SECRET)
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid webhook secret",
        )

    result = create_lead_service(lead, db)

    return {
        "message": "Lead received and analyzed successfully",
        **result,
    }
