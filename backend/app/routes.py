"""Les Routes API pour les tâches."""

from fastapi import APIRouter, HTTPException, status

from .models import Task, TaskCreate, TaskStatus, TaskUpdate
from .store import task_store

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", response_model=list[Task])
def list_tasks(status_filter: TaskStatus | None = None):
    return task_store.list_tasks(status=status_filter)

@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = task_store.get_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found",
        )
    return task

@router.post("", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(data: TaskCreate):
    return task_store.create_task(data)

@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, data: TaskUpdate):
    task = task_store.update_task(task_id, data)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found ",
        )
    return task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    if not task_store.delete_task(task_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found",
        )
