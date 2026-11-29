import pytest
from sqlalchemy import text
from sqlalchemy.orm import Session
from fastapi import FastAPI
from fastapi.testclient import TestClient

from src.scripts.csv_loaders import load_spare_parts_from_csv
from src.database import engine, session_maker, get_session
from src.main import create_app
from src.models import Base

@pytest.fixture(scope="session")
def db_engine():
    with engine.connect() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS pg_trgm;"))
        connection.commit()

    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="session", autouse=True)
def seed_mock_data(db_engine):
    import os
    from pathlib import Path
    base_dir = Path(os.path.abspath(__file__)).parent
    file_path = base_dir / "test_items.csv"

    with session_maker(bind=db_engine) as session:
        load_spare_parts_from_csv(str(file_path), session)
        session.commit()

@pytest.fixture(scope="function")
def db_session(db_engine):
    connection = db_engine.connect()
    transaction = connection.begin()
    with session_maker(bind=connection) as session:
        yield session
    transaction.rollback()
    connection.close()

@pytest.fixture
def app():
    _app = create_app()
    return _app

@pytest.fixture
def test_client(app: FastAPI, db_session: Session):
    app.dependency_overrides[get_session] = lambda: db_session
    # with TestClient(app) as client:
    #     yield client
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()

