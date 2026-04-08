"""Todo domain and request/response models."""

from datetime import datetime, UTC

from pydantic import BaseModel, Field, field_validator, model_validator


class TodoCreate(BaseModel):
    """Request model used when creating a new task."""

    # O titulo e obrigatorio porque uma tarefa sem nome perde o sentido.
    # A validacao por comprimento ajuda a produzir mensagens amigaveis
    # antes mesmo da regra chegar na camada de servico.
    title: str = Field(..., min_length=1, max_length=100, description="Short task title.")
    description: str = Field(default="", max_length=500, description="Optional task description.")

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        """Reject titles that only contain blank spaces."""
        # Usar strip evita aceitar entradas como "   ",
        # que tecnicamente tem caracteres mas semanticamente estao vazias.
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Title cannot be empty or only blank spaces.")
        return cleaned_value

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str) -> str:
        """Normalize description values."""
        # Esta normalizacao simples deixa os dados mais previsiveis
        # e mostra aos alunos que validacao tambem pode transformar.
        return value.strip()


class TodoUpdate(BaseModel):
    """Request model used when updating an existing task."""

    # No update, todos os campos sao opcionais porque o cliente
    # pode querer alterar apenas uma parte do recurso.
    title: str | None = Field(default=None, min_length=1, max_length=100, description="Updated task title.")
    description: str | None = Field(default=None, max_length=500, description="Updated task description.")
    is_completed: bool | None = Field(default=None, description="Updated completion status.")

    @field_validator("title")
    @classmethod
    def validate_optional_title(cls, value: str | None) -> str | None:
        """Reject empty titles when the field is provided."""
        if value is None:
            return value

        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Title cannot be empty or only blank spaces.")
        return cleaned_value

    @field_validator("description")
    @classmethod
    def validate_optional_description(cls, value: str | None) -> str | None:
        """Normalize descriptions when present."""
        if value is None:
            return value
        return value.strip()

    @model_validator(mode="after")
    def validate_at_least_one_field(self) -> "TodoUpdate":
        """Ensure the update payload is not empty."""
        # Esta regra evita um PATCH sem efeito, o que ajuda
        # a ensinar que nem toda estrutura tecnicamente valida
        # faz sentido para o negocio.
        if all(value is None for value in (self.title, self.description, self.is_completed)):
            raise ValueError("At least one field must be provided for update.")
        return self


class TodoStatusUpdate(BaseModel):
    """Request model used to mark a task as completed or uncompleted."""

    # Um modelo especifico deixa a intencao da rota muito clara.
    is_completed: bool = Field(..., description="New completion status for the task.")


class Todo(BaseModel):
    """Represents a task stored by the service layer."""

    # Este modelo representa a entidade principal do dominio
    # para este projeto educacional.
    id: int = Field(description="Unique task identifier.")
    title: str = Field(description="Short task title.")
    description: str = Field(description="Task description.")
    is_completed: bool = Field(description="Whether the task is completed.")
    created_at: datetime = Field(description="When the task was created.")
    updated_at: datetime = Field(description="When the task was last updated.")

    @classmethod
    def new(cls, task_id: int, title: str, description: str) -> "Todo":
        """Factory method that creates a new Todo with timestamps."""
        # Um factory method simples evita repetir a mesma logica
        # de inicializacao em varios pontos do codigo.
        now = datetime.now(UTC)
        return cls(
            id=task_id,
            title=title,
            description=description,
            is_completed=False,
            created_at=now,
            updated_at=now,
        )
