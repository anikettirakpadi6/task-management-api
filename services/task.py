from sqlalchemy.orm import Session
from models.task import Task
from schemas.task import TaskCreate, TaskStatusUpdate


def create_task(db: Session, task_data: TaskCreate):

    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        priority=task_data.priority,
        status="pending",
        created_by=task_data.created_by,
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def get_all_tasks(db: Session):
    return db.query(Task).all()


def get_task_by_id(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).first()


def update_task_status(db: Session, task_id: int, task_data: TaskStatusUpdate):

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return None

    task.status = task_data.status

    db.commit()
    db.refresh(task)

    return task


def delete_task(db: Session, task_id: int):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return None

    db.delete(task)
    db.commit()

    return task
