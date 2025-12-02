from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from backend.core.config import settings

# For local development default to sqlite; SQLite needs check_same_thread
if settings.DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False},
        future=True,
    )
else:
    engine = create_engine(settings.DATABASE_URL, future=True)

SessionLocal = sessionmaker(
    bind=engine, autocommit=False, autoflush=False, future=True
)

Base = declarative_base()


def get_db():
    """Yield a SQLAlchemy session and ensure it is closed afterwards.

    Intended to be used as a FastAPI dependency (Depends(get_db)).
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
