from pydantic import BaseModel, Field
from uuid import UUID
from enum import Enum
from typing import Optional


class TaskStatus(str, Enum):
    CREATED = "created"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class TaskBase(BaseModel):
    title: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    status: TaskStatus = Field(default=TaskStatus.CREATED)


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    status: Optional[TaskStatus] = None


class TaskCreate(TaskBase):
    pass


class Task(TaskBase):
    id: UUID

    class Config:
        from_attributes = True