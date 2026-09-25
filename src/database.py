from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from src.models import Base

from src.config import settings

engine = create_engine(
    url=settings.DATABASE_URL_psycopg,
    echo=True,
    pool_size=5,
    max_overflow=10
)
session_maker = sessionmaker(engine)


def get_session() -> Generator[Session, None, None]:
    with session_maker() as session:
        yield session
