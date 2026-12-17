from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///app/database/db.db"

engine = create_engine(url=DATABASE_URL)


class Base(DeclarativeBase):
    """Declarative Base"""


SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

from app.models import task

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
