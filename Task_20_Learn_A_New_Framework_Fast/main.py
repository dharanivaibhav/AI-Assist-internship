"""Task Management REST API built with FastAPI and Pydantic v2 (Task 20)."""

from typing import Dict, List
from fastapi import FastAPI, HTTPException, status

from models import TaskCreate, TaskResponse, TaskUpdate

app = FastAPI(
    title="Student Task Management REST API",
    description="Beginner-friendly FastAPI REST API with Pydantic v2 validation and Swagger UI.",
    version="1.0.0",
)

_tasks: List[Dict[str, object]] = []
_next_task_id = 1


def reset_tasks(seed: bool = True) -> None:
    """Reset the in-memory task store, optionally seeding sample tasks."""
    global _next_task_id
    _tasks.clear()
    _next_task_id = 1

    if seed:
        sample_items = [
            {
                "title": "Explore FastAPI Swagger UI",
                "description": "Open /docs and test endpoints interactively",
                "priority": "high",
                "completed": False,
            },
            {
                "title": "Verify Pydantic v2 validators",
                "description": "Reject blank task names cleanly",
                "priority": "medium",
                "completed": True,
            },
        ]
        for item in sample_items:
            _tasks.append({"id": _next_task_id, **item})
            _next_task_id += 1


def _validate_positive_id(task_id: int) -> None:
    if task_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Task ID must be a positive integer.",
        )


def _find_task_index(task_id: int) -> int:
    _validate_positive_id(task_id)
    for index, task in enumerate(_tasks):
        if task["id"] == task_id:
            return index
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with ID {task_id} was not found.",
    )


reset_tasks(seed=True)


@app.get("/", tags=["General"])
def read_welcome() -> Dict[str, str]:
    """Return a welcome message and Swagger documentation URL."""
    return {
        "message": "Welcome to the FastAPI Task Management REST API!",
        "docs_url": "/docs",
        "openapi_url": "/openapi.json",
    }


@app.get("/tasks", response_model=List[TaskResponse], tags=["Tasks"])
def get_all_tasks() -> List[Dict[str, object]]:
    """Return all tasks currently stored in memory."""
    return [dict(task) for task in _tasks]


@app.get("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
def get_task_by_id(task_id: int) -> Dict[str, object]:
    """Retrieve a single task by its positive integer ID."""
    index = _find_task_index(task_id)
    return dict(_tasks[index])


@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
)
def create_task(payload: TaskCreate) -> Dict[str, object]:
    """Create a new task validated by Pydantic."""
    global _next_task_id
    new_task: Dict[str, object] = {
        "id": _next_task_id,
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority,
        "completed": False,
    }
    _tasks.append(new_task)
    _next_task_id += 1
    return dict(new_task)


@app.put("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
def update_task(task_id: int, payload: TaskUpdate) -> Dict[str, object]:
    """Update an existing task's fields."""
    index = _find_task_index(task_id)
    updates = payload.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Provide at least one field to update.",
        )

    _tasks[index].update(updates)
    return dict(_tasks[index])


@app.delete("/tasks/{task_id}", tags=["Tasks"])
def delete_task(task_id: int) -> Dict[str, object]:
    """Delete a task by ID and return confirmation."""
    index = _find_task_index(task_id)
    deleted_task = _tasks.pop(index)
    return {
        "message": f"Task #{task_id} deleted successfully.",
        "deleted_task": dict(deleted_task),
    }
