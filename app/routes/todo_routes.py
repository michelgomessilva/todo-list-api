"""HTTP routes for Todo operations."""

from fastapi import APIRouter, status

from app.models.common import ApiResponse
from app.models.todo import Todo, TodoCreate, TodoStatusUpdate, TodoUpdate
from app.services.todo_service import TodoService

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# Este servico e mantido em memoria de forma simples para focar
# no aprendizado de arquitetura basica antes de introduzir banco de dados.
todo_service = TodoService()


@router.post("", response_model=ApiResponse[Todo], status_code=status.HTTP_201_CREATED)
async def create_task(payload: TodoCreate) -> ApiResponse[Todo]:
    """Create a new task."""
    task = todo_service.create_task(payload)
    return ApiResponse(message="Task created successfully.", data=task)


@router.get("", response_model=ApiResponse[list[Todo]])
async def list_tasks() -> ApiResponse[list[Todo]]:
    """List all tasks."""
    tasks = todo_service.list_tasks()
    return ApiResponse(message="Tasks retrieved successfully.", data=tasks)


@router.get("/{task_id}", response_model=ApiResponse[Todo])
async def get_task_by_id(task_id: int) -> ApiResponse[Todo]:
    """Return a single task by id."""
    task = todo_service.get_task_by_id(task_id)
    return ApiResponse(message="Task retrieved successfully.", data=task)


@router.put("/{task_id}", response_model=ApiResponse[Todo])
async def update_task(task_id: int, payload: TodoUpdate) -> ApiResponse[Todo]:
    """Update fields of a task."""
    task = todo_service.update_task(task_id, payload)
    return ApiResponse(message="Task updated successfully.", data=task)


@router.patch("/{task_id}/completion", response_model=ApiResponse[Todo])
async def update_task_completion(task_id: int, payload: TodoStatusUpdate) -> ApiResponse[Todo]:
    """Mark a task as completed or uncompleted."""
    task = todo_service.set_task_completion(task_id, payload)
    return ApiResponse(message="Task completion updated successfully.", data=task)


@router.delete("/{task_id}", response_model=ApiResponse[dict[str, str]])
async def delete_task(task_id: int) -> ApiResponse[dict[str, str]]:
    """Delete a task by id."""
    todo_service.delete_task(task_id)
    return ApiResponse(
        message="Task deleted successfully.",
        data={"deleted_task_id": str(task_id)},
    )
