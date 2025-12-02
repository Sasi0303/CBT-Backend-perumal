import json
import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.jwt_handler import get_current_user
from backend.models.notification_model import Notification
from backend.models.user_model import User
from backend.schemas.notification_schema import (
    NotificationCreate, NotificationOut)

router = APIRouter(prefix="/notifications", tags=["Notifications"])


# UUID generator
def generate_id() -> str:
    return str(uuid.uuid4())


# =======================================================
# 1️⃣ SEND NOTIFICATION  (AUTO: sender username + role)
# =======================================================
@router.post("/", response_model=NotificationOut)
def send_notification(
    payload: NotificationCreate,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),  # logged user auto detected
):

    # target users already cleaned in schema
    target_users = payload.target_user_usernames or []

    notif = Notification(
        id=generate_id(),
        title=payload.title.strip(),
        body=payload.body.strip(),

        target_type=payload.target_type,
        target_role=payload.target_role,
        target_user_usernames=json.dumps(target_users),

        # ⭐ Auto sender info
        sentByUsername=current.username.upper(),
        sentByRole=current.role,
    )

    db.add(notif)
    db.commit()
    db.refresh(notif)

    return NotificationOut(
        id=notif.id,
        title=notif.title,
        body=notif.body,
        target_type=notif.target_type,
        target_role=notif.target_role,
        target_user_usernames=target_users,
        sentByUsername=notif.sentByUsername,
        sentByRole=notif.sentByRole,
        createdAt=notif.createdAt,
    )


# =======================================================
# 2️⃣ LIST ALL NOTIFICATIONS
# =======================================================
@router.get("/", response_model=list[NotificationOut])
def list_notifications(db: Session = Depends(get_db)):
    notifs = (
        db.query(Notification)
        .order_by(Notification.createdAt.desc())
        .all()
    )

    return [
        NotificationOut(
            id=n.id,
            title=n.title,
            body=n.body,
            target_type=n.target_type,
            target_role=n.target_role,
            target_user_usernames=json.loads(n.target_user_usernames or "[]"),
            sentByUsername=n.sentByUsername,
            sentByRole=n.sentByRole,
            createdAt=n.createdAt,
        )
        for n in notifs
    ]


# =======================================================
# 3️⃣ USER INBOX  (FILTER BY: ALL / ROLE / USERS)
# =======================================================
@router.get("/inbox", response_model=list[NotificationOut])
def my_inbox(
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user),
):

    username = current.username.upper()
    role = current.role

    notifs = (
        db.query(Notification)
        .order_by(Notification.createdAt.desc())
        .all()
    )

    inbox = []

    for n in notifs:
        target_users = json.loads(n.target_user_usernames or "[]")

        include = (
            n.target_type == "ALL"
            or (n.target_type == "ROLE" and n.target_role == role)
            or (n.target_type == "USERS" and username in target_users)
        )

        if include:
            inbox.append(
                NotificationOut(
                    id=n.id,
                    title=n.title,
                    body=n.body,
                    target_type=n.target_type,
                    target_role=n.target_role,
                    target_user_usernames=target_users,
                    sentByUsername=n.sentByUsername,
                    sentByRole=n.sentByRole,
                    createdAt=n.createdAt,
                )
            )

    return inbox
