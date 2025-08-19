from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List

from database import get_db, create_task, get_tasks, mark_task_done
from models import Task

app = FastAPI(title="Origin Beta 0.1", version="0.1.0")

# Pydantic models for request/response
class TaskCreate(BaseModel):
    title: str

class TaskResponse(BaseModel):
    id: int
    title: str
    done: bool

    class Config:
        from_attributes = True

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello from Origin Beta 0.1", "status": "running", "endpoints": ["/tasks", "/tasks/{id}/complete"]}

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "version": "0.1.0"}

# Create a new task
@app.post("/tasks", response_model=TaskResponse)
def add_task(task: TaskCreate, db: Session = Depends(get_db)):
    return create_task(db, task.title)

# Get all tasks
@app.get("/tasks", response_model=List[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    return get_tasks(db)

# Mark task as complete
@app.put("/tasks/{task_id}/complete", response_model=TaskResponse)
def complete_task(task_id: int, db: Session = Depends(get_db)):
    task = mark_task_done(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task