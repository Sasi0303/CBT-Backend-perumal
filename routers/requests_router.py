from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models.requests_model import RequestItem


router = APIRouter(prefix="/requests", tags=["Requests"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("")
def get_requests(db: Session = Depends(get_db)):
    return db.query(RequestItem).all()
