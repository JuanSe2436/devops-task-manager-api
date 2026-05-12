"""Integration tests for the Task Manager API."""

from __future__ import annotations

import os
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app.database import Base, TaskDB, get_db  # noqa: E402
from app.main import app  # noqa: E402

TEST_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db() -> Generator[Session, None, None]:
    """Provide an isolated in-memory database session for each request."""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_db() -> Generator[None, None, None]:
    """Create a clean schema before each test and drop it afterwards."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def _create_task_in_db(
    title: str = "Tarea inicial",
    description: str | None = "Descripcion inicial",
    completed: bool = False,
) -> int:
    """Insert one task directly in the test database and return its id."""
    db = TestingSessionLocal()
    try:
        task = TaskDB(title=title, description=description, completed=completed)
        db.add(task)
        db.commit()
        db.refresh(task)
        return int(task.id)
    finally:
        db.close()


def test_health_check() -> None:
    """Return the liveness payload."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_task() -> None:
    """Create one task with description."""
    response = client.post("/tasks/", json={"title": "Mi tarea", "description": "Desc"})

    assert response.status_code == 201
    assert response.json()["title"] == "Mi tarea"
    assert response.json()["description"] == "Desc"
    assert response.json()["completed"] is False


def test_create_task_sin_descripcion() -> None:
    """Create one task without sending the optional description."""
    response = client.post("/tasks/", json={"title": "Sin descripcion"})

    assert response.status_code == 201
    assert response.json()["title"] == "Sin descripcion"
    assert response.json()["description"] is None
    assert response.json()["completed"] is False


def test_listar_tareas_vacia() -> None:
    """Return an empty list when there are no tasks."""
    response = client.get("/tasks/")

    assert response.status_code == 200
    assert response.json() == []


def test_listar_tareas() -> None:
    """Return the created tasks."""
    _create_task_in_db(title="Tarea A", description="Uno")
    _create_task_in_db(title="Tarea B", description="Dos", completed=True)

    response = client.get("/tasks/")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert {task["title"] for task in response.json()} == {"Tarea A", "Tarea B"}


def test_get_task_existente() -> None:
    """Return one task when the id exists."""
    task_id = _create_task_in_db(title="Buscar", description="Detalle")

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Buscar"


def test_get_task_no_existente() -> None:
    """Return 404 when the task does not exist."""
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Tarea no encontrada"}


def test_update_task() -> None:
    """Update only the provided fields for an existing task."""
    task_id = _create_task_in_db(title="Pendiente", description="Antes", completed=False)

    response = client.put(
        f"/tasks/{task_id}",
        json={"description": "Despues", "completed": True},
    )

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Pendiente"
    assert response.json()["description"] == "Despues"
    assert response.json()["completed"] is True


def test_update_task_no_existente() -> None:
    """Return 404 when updating a missing task."""
    response = client.put("/tasks/999", json={"completed": True})

    assert response.status_code == 404
    assert response.json() == {"detail": "Tarea no encontrada"}


def test_eliminar_tarea() -> None:
    """Delete an existing task and make it unavailable afterwards."""
    task_id = _create_task_in_db(title="Eliminar", description="Temporal")

    response = client.delete(f"/tasks/{task_id}")
    get_response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 204
    assert response.content == b""
    assert get_response.status_code == 404


def test_eliminar_tarea_no_existente() -> None:
    """Return 404 when deleting a missing task."""
    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Tarea no encontrada"}

