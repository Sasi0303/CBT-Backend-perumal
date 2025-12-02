# pylint: disable=missing-function-docstring
# pylint: disable=missing-module-docstring

from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.jwt_handler import get_current_user
from backend.database import get_db
from backend.models.credentials_model import PlatformCredential
from backend.schemas.credential_schema import CredentialCreate, CredentialOut

router = APIRouter(prefix="/credentials", tags=["Credentials"])
# pylint: disable=missing-function-docstring
# pylint: disable=missing-module-docstring


@router.post("/", response_model=CredentialOut)
def add_credential(
    payload: CredentialCreate,
    db: Session = Depends(get_db),
    _current=Depends(get_current_user),
):
    row = PlatformCredential(
        website=payload.website.strip(),
        username=payload.username.strip(),
        password=payload.password.strip(),
        notes=(payload.notes or "").strip(),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@router.get("/", response_model=List[CredentialOut])
def list_credentials(
    db: Session = Depends(get_db),
    _current=Depends(get_current_user),
):
    rows = (
        db.query(PlatformCredential).order_by(
            PlatformCredential.createdAt.desc()).all()
    )
    return rows


@router.delete("/{cred_id}")
def delete_credential(
    cred_id: int,
    db: Session = Depends(get_db),
    _current=Depends(get_current_user),
):
    row = db.query(PlatformCredential).get(cred_id)
    if not row:
        raise HTTPException(status_code=404, detail="Credential not found")
    db.delete(row)
    db.commit()
    return {"detail": "Deleted"}
