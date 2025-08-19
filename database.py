from sqlalchemy.orm import Session
from models import SessionLocal, Task

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_task(db: Session, title: str):
    """Create a new task"""
    db_task = Task(title=title, done=False)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(db: Session):
    """Get all tasks"""
    return db.query(Task).all()

def mark_task_done(db: Session, task_id: int):
    """Mark a task as completed"""
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        task.done = True
        db.commit()
        db.refresh(task)
    return task