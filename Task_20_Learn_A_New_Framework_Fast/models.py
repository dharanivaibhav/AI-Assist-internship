"""Pydantic v2 request and response models for the Task Management REST API."""

from typing import Literal, Optional
from pydantic import BaseModel, Field, field_validator

PriorityLevel = Literal["low", "medium", "high"]


class TaskCreate(BaseModel):
    """Request body schema for creating a new task."""

    title: str = Field(..., min_length=1, max_length=120, description="Short task title.")
    description: str = Field(default="", max_length=500, description="Optional task details.")
    priority: PriorityLevel = Field(default="medium", description="Task priority level.")

    @field_validator("title")
    @classmethod
    def validate_non_blank_title(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Task title cannot be empty or whitespace only.")
        return cleaned

    @field_validator("description")
    @classmethod
    def normalize_description(cls, value: str) -> str:
        return value.strip()


class TaskUpdate(BaseModel):
    """Request body schema for updating an existing task."""

    title: Optional[str] = Field(default=None, min_length=1, max_length=120)
    description: Optional[str] = Field(default=None, max_length=500)
    priority: Optional[PriorityLevel] = None
    completed: Optional[bool] = None

    @field_validator("title")
    @classmethod
    def validate_optional_title(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Task title cannot be empty or whitespace only.")
        return cleaned

    @field_validator("description")
    @classmethod
    def normalize_optional_description(cls, value: Optional[str]) -> Optional[str]:
        return None if value is None else value.strip()


class TaskResponse(BaseModel):
    """Response schema returned for a task item."""

    id: int
    title: str
    description: str
    priority: PriorityLevel
    completed: bool
