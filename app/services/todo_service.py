"""Business logic for Todo operations using SQLAlchemy."""

from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.models.todo import Todo, TodoCreate, TodoStatusUpdate, TodoUpdate
from app.models.todo_table import TodoTable


class TodoService:
    """Provide CRUD operations for Todo items using the database."""

    # O servico recebe a sessao por injecao de dependencia.
    # Isso facilita testes e mantem o servico desacoplado do banco.
    def __init__(self, db: Session) -> None:
        self.db = db

    def _to_schema(self, row: TodoTable) -> Todo:
        """Convert an ORM row into a Pydantic schema."""
        # Separar o modelo ORM do modelo Pydantic evita vazar
        # detalhes do banco para as camadas superiores.
        return Todo(
            id=row.id,
            title=row.title,
            description=row.description,
            is_completed=row.is_completed,
            created_at=row.created_at,
            updated_at=row.updated_at,
        )

    def create_task(self, payload: TodoCreate) -> Todo:
        """Insert a new task in the database."""
        now = datetime.now(UTC)
        row = TodoTable(
            title=payload.title,
            description=payload.description,
            is_completed=False,
            created_at=now,
            updated_at=now,
        )
        self.db.add(row)
        self.db.commit()
        # refresh carrega o id gerado pelo banco de volta no objeto.
        self.db.refresh(row)
        return self._to_schema(row)

    def list_tasks(self) -> list[Todo]:
        """Return all tasks ordered by id."""
        rows = self.db.query(TodoTable).order_by(TodoTable.id).all()
        return [self._to_schema(row) for row in rows]

    def get_task_by_id(self, task_id: int) -> Todo:
        """Return a task or raise a domain error if not found."""
        row = self.db.get(TodoTable, task_id)
        if row is None:
            raise NotFoundError(resource_name="Task", resource_id=task_id)
        return self._to_schema(row)

    def update_task(self, task_id: int, payload: TodoUpdate) -> Todo:
        """Update only the fields provided by the client."""
        row = self.db.get(TodoTable, task_id)
        if row is None:
            raise NotFoundError(resource_name="Task", resource_id=task_id)

        for field, value in payload.model_dump(exclude_none=True).items():
            setattr(row, field, value)
        row.updated_at = datetime.now(UTC)

        self.db.commit()
        self.db.refresh(row)
        return self._to_schema(row)

    def delete_task(self, task_id: int) -> None:
        """Delete a task from the database."""
        row = self.db.get(TodoTable, task_id)
        if row is None:
            raise NotFoundError(resource_name="Task", resource_id=task_id)
        self.db.delete(row)
        self.db.commit()

    def set_task_completion(self, task_id: int, payload: TodoStatusUpdate) -> Todo:
        """Mark a task as completed or uncompleted."""
        row = self.db.get(TodoTable, task_id)
        if row is None:
            raise NotFoundError(resource_name="Task", resource_id=task_id)
        row.is_completed = payload.is_completed
        row.updated_at = datetime.now(UTC)
        self.db.commit()
        self.db.refresh(row)
        return self._to_schema(row)
