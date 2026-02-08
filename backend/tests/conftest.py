import pytest
from sqlmodel import create_engine, Session
from sqlmodel.pool import StaticPool
from src.models.task import Task, User
from src.main import app
from fastapi.testclient import TestClient


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    # Create all tables
    from src.models.task import Task
    from src.models.user import User
    from src.main import SQLModel
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session):
    def get_db_session_override():
        return session

    # Assuming we have a way to override the database session dependency
    # This would depend on how the dependency is defined in main.py
    # app.dependency_overrides[get_db_session] = get_db_session_override

    client = TestClient(app)
    yield client
    # app.dependency_overrides.clear()