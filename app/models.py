"""Pydantic schemas for request validation and response serialization."""

from pydantic import BaseModel, ConfigDict


class TaskCreate(BaseModel):
    """Payload used to create a task."""

    title: str
    description: str | None = None


class TaskUpdate(BaseModel):
    """Payload used to update a task partially."""

    title: str | None = None
    description: str | None = None
    completed: bool | None = None


class TaskResponse(BaseModel):
    """Serialized task returned by the API."""

    id: int
    title: str
    description: str | None = None
    completed: bool

    model_config = ConfigDict(from_attributes=True)

