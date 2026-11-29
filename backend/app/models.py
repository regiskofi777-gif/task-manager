"""Modèles Pydantic"""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field

class TaskStatus(str, Enum):
    """Statuts possibles d'une tâche."""
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"

class TaskBase(BaseModel):
    """Champs communs à toutes les tâches."""
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=2000)
    status: TaskStatus = TaskStatus.TODO

class TaskCreate(TaskBase):
    """Modèle pour les tâches (POST)"""
    pass

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, max_length=2000)
    status: TaskStatus | None = None

class Task(TaskBase):
    """Reponse API"""
    id: int
    created_at: datetime
    updated_at: datetime