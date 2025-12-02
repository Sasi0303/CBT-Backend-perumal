from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.staff_notification_model import StaffNotification
from backend.schemas.staff_notification_schema import StaffNotificationCreate

import uuid
from datetime import datetime

router = APIRouter(prefix="/staff-notifications", tags=["Staff Notifications"])


# POST — Send Notification
@router.post("/send")
def send_staff_notification(
    data: StaffNotificationCreate,
    db: Session = Depends(get_db),
):
    note = StaffNotification(
        id=str(uuid.uuid4()),
        title=data.title,
        body=data.body,
        sentBy=data.sentBy,
        sentByRole=data.sentByRole,
        toType=data.toType,  # ALL_STAFF / ROLE / USER
        role=data.role,
        userId=data.userId,
        createdAt=datetime.utcnow(),
        isRead=False,
    )

    db.add(note)
    db.commit()
    db.refresh(note)

    return {"message": "Notification sent successfully", "id": note.id}


# GET — Inbox based on STAFF ROLE
@router.get("/inbox/{role}")
def staff_inbox(role: str, db: Session = Depends(get_db)):
    notes = db.query(StaffNotification).all()

    filtered = [
        n
        for n in notes
        if n.toType == "ALL_STAFF" or (n.toType == "ROLE" and n.role == role)
    ]

    return [
        {
            "id": n.id,
            "title": n.title,
            "body": n.body,
            "sentBy": n.sentBy,
            "sentByRole": n.sentByRole,
            "createdAt": n.createdAt,
            "isRead": n.isRead,
        }
        for n in filtered
    ]
