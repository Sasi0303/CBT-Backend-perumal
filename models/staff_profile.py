# pylint: disable=missing-module-docstring
# pylint: disable=missing-class-docstring

from datetime import datetime
from sqlalchemy import Column, String, DateTime
from backend.database import Base


class StaffProfile(Base):
    __tablename__ = "staff_profiles"

    id = Column(String, primary_key=True, index=True)
    userId = Column(String, unique=True, index=True)

    department = Column(String, nullable=True)
    position = Column(String, nullable=True)
    employeeCode = Column(String, nullable=True)

    dateOfJoin = Column(String, nullable=True)
    gender = Column(String, nullable=True)
    dob = Column(String, nullable=True)
    bloodGroup = Column(String, nullable=True)
    address = Column(String, nullable=True)

    monthlySalary = Column(String, nullable=True)
    yearlySalary = Column(String, nullable=True)

    status = Column(String, default="ACTIVE")
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
