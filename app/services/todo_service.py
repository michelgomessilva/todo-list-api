"""Business logic for the in-memory Todo store."""

from datetime import datetime, UTC

from app.core.exceptions import NotFoundError
from app.models.todo import Todo, TodoCreate, TodoStatusUpdate, TodoUpdate


class TodoService:
    """Provide CRUD operations for Todo items."""

    # Esta classe concentra a regra de negocio.
    # As rotas delegam para o servico para evitar misturar
    # HTTP, validacao de entrada e regra de dominio.
    def __init__(self) -> None:
        self._tasks: dict[int, Todo] = {}
        self._next_id = 1

    def create_task(self, payload: TodoCreate) -> Todo:
        """Create a new task and store it in memory."""
        task = Todo.new(
            task_id=self._next_id,
            title=payload.title,
            description=payload.description,
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def list_tasks(self) -> list[Todo]:
        """Return all tasks in creation order."""
        # Ordenar por id torna o comportamento previsivel
        # durante testes manuais e demonstracoes.
        return sorted(self._tasks.values(), key=lambda task: task.id)

    def get_task_by_id(self, task_id: int) -> Todo:
        """Return a task or raise a clear domain error."""
        # Esta guard clause evita identacao desnecessaria e
        # torna o caminho de erro explicito logo no inicio.
        task = self._tasks.get(task_id)
        if task is None:
            raise NotFoundError(resource_name="Task", resource_id=task_id)
        return task

    def update_task(self, task_id: int, payload: TodoUpdate) -> Todo:
        """Update task fields that were provided by the client."""
        task = self.get_task_by_id(task_id)

        updated_data = payload.model_dump(exclude_none=True)
        if "title" in updated_data:
            task.title = updated_data["title"]
        if "description" in updated_data:
            task.description = updated_data["description"]
        if "is_completed" in updated_data:
            task.is_completed = updated_data["is_completed"]

        task.updated_at = datetime.now(UTC)
        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task from the in-memory store."""
        self.get_task_by_id(task_id)
        del self._tasks[task_id]

    def set_task_completion(self, task_id: int, payload: TodoStatusUpdate) -> Todo:
        """Mark a task as completed or uncompleted."""
        task = self.get_task_by_id(task_id)
        task.is_completed = payload.is_completed
        task.updated_at = datetime.now(UTC)
        return task
