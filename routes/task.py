from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal # type: ignore
from schemas import TaskCreate, TaskResponse, TaskUpdate # type: ignore
from models import User # type: ignore
from routes.user import get_current_user # type: ignore
from utils.response import success_response # type: ignore
from services.task_service import get_tasks # type: ignore

router = APIRouter()

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/tasks")
def create_new_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_task =  task_service.create_task( # type: ignore
        db,
        task.title,
        task.description,
        current_user.id
    )

    return success_response("Task created successfully", new_task)


@router.get("/tasks")
def read_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    tasks = get_tasks(db, current_user.id) # type: ignore
    return success_response("Tasks fetched successfully", tasks)


@router.put("/tasks/{task_id}")
def update_existing_task(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    updated_task = task_service.update_task( # type: ignore
        db,
        task_id,
        task.title,
        task.description,
        current_user.id
    )

    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found or not authorized")

    return success_response("Task updated successfully", updated_task)


@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = task_service.delete_task(db, task_id, current_user.id) # type: ignore

    if not task:
        raise HTTPException(status_code=404, detail="Task not found or not authorized")

    return {
        "message": "Task deleted successfully"
    }