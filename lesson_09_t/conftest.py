from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session, sessionmaker
import pytest


DATABASE_URL = "postgresql://postgres:47526@localhost:5432/QAH"

engine = create_engine(DATABASE_URL, future=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_session():
    """Сессия с откатом после использования — основа стабильных тестов."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


@pytest.fixture()
def session():
    return next(get_session())