from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.task import TaskCreate, TaskResponse, TaskStatusUpdate
from services.task import (
    create_task,
    get_all_tasks,
    get_task_by_id,
    update_task_status,
    delete_task,
)

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/", response_model=TaskResponse, status_code=201)
def add_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    return create_task(db, task_data)


@router.get("/", response_model=list[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    return get_all_tasks(db)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found!")

    return task


@router.patch("/{task_id}/status", response_model=TaskResponse)
def change_task_status(
    task_id: int, task_data: TaskStatusUpdate, db: Session = Depends(get_db)
):
    task = update_task_status(db, task_id, task_data)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}")
def remove_task(task_id: int, db: Session = Depends(get_db)):
    task = delete_task(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {
        "message": "Task deleted successfully",
        "task": {"id": task.id, "title": task.title},
    }
