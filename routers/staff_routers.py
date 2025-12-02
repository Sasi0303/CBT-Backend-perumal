from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session


from backend.database import get_db
from backend.models.user_model import User
from backend.models.staff_model import StaffProfile
from backend.schemas.staff_schema import StaffCreate, StaffOut

import uuid
from datetime import datetime

router = APIRouter(prefix="/staff", tags=["Staff"])


@router.get("/", response_model=list[StaffOut])
def get_staff(db: Session = Depends(get_db)):
    users = db.query(User).filter(User.role != "STUDENT").all()
    profiles = db.query(StaffProfile).all()

    result = []
    for u in users:
        profile = next((p for p in profiles if p.userId == u.id), None)
        result.append(
            StaffOut(
                id=u.id,
                displayName=u.displayName,
                department=profile.department if profile else None,
                position=profile.position if profile else None,
                phone=u.phone,
                status=profile.status if profile else "ACTIVE",
            )
        )
    return result


@router.post("/create")
def create_staff(data: StaffCreate, db: Session = Depends(get_db)):
    userId = str(uuid.uuid4())

    # Create User entry
    user = User(
        id=userId,
        username=data.displayName.lower().replace(" ", "") + str(
            uuid.uuid4())[:4],
        displayName=data.displayName,
        role="STAFF",
        email=data.email,
        phone=data.phone,
        active=True,
        createdAt=datetime.utcnow(),
    )
    db.add(user)

    # Create Profile Entry
    profile = StaffProfile(
        id=str(uuid.uuid4()),
        userId=userId,
        department=data.department,
        position=data.position,
        employeeCode="CBT-" + str(uuid.uuid4())[:4],
        monthlySalary=data.monthlySalary,
        yearlySalary=data.yearlySalary,
        status="ACTIVE",
        createdAt=datetime.utcnow(),
    )
    db.add(profile)

    db.commit()
    db.refresh(user)
    db.refresh(profile)
    return {"message": "Staff created successfully", "userId": userId}


@router.get("/{userId}", response_model=StaffOut)
def get_single_staff(userId: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == userId).first()
    profile = db.query(StaffProfile).filter(
        StaffProfile.userId == userId).first()

    if not user:
        raise HTTPException(status_code=404, detail="Staff not found")

    return StaffOut(
        id=user.id,
        displayName=user.displayName,
        department=profile.department if profile else None,
        position=profile.position if profile else None,
        phone=user.phone,
        status=profile.status if profile else "ACTIVE",
    )
