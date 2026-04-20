"""HTTP routes for Todo operations."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.common import ApiResponse
from app.models.todo import Todo, TodoCreate, TodoStatusUpdate, TodoUpdate
from app.services.todo_service import TodoService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=ApiResponse[Todo], status_code=status.HTTP_201_CREATED)
async def create_task(payload: TodoCreate, db: Session = Depends(get_db)) -> ApiResponse[Todo]:
    """Create a new task."""
    task = TodoService(db).create_task(payload)
    return ApiResponse(message="Task created successfully.", data=task)


@router.get("", response_model=ApiResponse[list[Todo]])
async def list_tasks(db: Session = Depends(get_db)) -> ApiResponse[list[Todo]]:
    """List all tasks."""
    tasks = TodoService(db).list_tasks()
    return ApiResponse(message="Tasks retrieved successfully.", data=tasks)


@router.get("/{task_id}", response_model=ApiResponse[Todo])
async def get_task_by_id(task_id: int, db: Session = Depends(get_db)) -> ApiResponse[Todo]:
    """Return a single task by id."""
    task = TodoService(db).get_task_by_id(task_id)
    return ApiResponse(message="Task retrieved successfully.", data=task)


@router.put("/{task_id}", response_model=ApiResponse[Todo])
async def update_task(task_id: int, payload: TodoUpdate, db: Session = Depends(get_db)) -> ApiResponse[Todo]:
    """Update fields of a task."""
    task = TodoService(db).update_task(task_id, payload)
    return ApiResponse(message="Task updated successfully.", data=task)


@router.patch("/{task_id}/completion", response_model=ApiResponse[Todo])
async def update_task_completion(task_id: int, payload: TodoStatusUpdate, db: Session = Depends(get_db)) -> ApiResponse[Todo]:
    """Mark a task as completed or uncompleted."""
    task = TodoService(db).set_task_completion(task_id, payload)
    return ApiResponse(message="Task completion updated successfully.", data=task)


@router.delete("/{task_id}", response_model=ApiResponse[dict[str, str]])
async def delete_task(task_id: int, db: Session = Depends(get_db)) -> ApiResponse[dict[str, str]]:
    """Delete a task by id."""
    TodoService(db).delete_task(task_id)
    return ApiResponse(message="Task deleted successfully.", data={"deleted_task_id": str(task_id)})
