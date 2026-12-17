from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskResponse

router = APIRouter()

db_dependency = Annotated[Session, Depends(get_db)]


@router.get("/", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)
def get_tasks(db: db_dependency):
    tasks = db.scalars(select(Task)).all()
    if tasks is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No pending tasks"
        )
    return tasks


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate, db: db_dependency):

    task_exist = db.scalar(
        select(Task).where(Task.description == task_data.description)
    )

    if task_exist is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Task already created"
        )

    task = Task(**task_data.model_dump())

    db.add(task)
    db.commit()
    db.refresh(task)

    return task
