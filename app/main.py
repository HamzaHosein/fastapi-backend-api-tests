from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from .db import Base, engine, SessionLocal
from .models import User, Task
from .schemas import (
    UserCreate,
    UserOut,
    LoginRequest,
    TokenOut,
    TaskCreate,
    TaskOut,
)
from .auth import issue_token, get_current_user

app = FastAPI(title="TaskTracker API")

# Create tables on startup (simple + fine for portfolio)
Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/users", response_model=UserOut, status_code=201)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=409, detail="Email already exists")

    user = User(email=payload.email, password=payload.password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/auth/login", response_model=TokenOut)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or user.password != payload.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"token": issue_token(user.id)}


@app.post("/tasks", response_model=TaskOut, status_code=201)
def create_task(
        payload: TaskCreate,
        db: Session = Depends(get_db),
        authorization: str | None = Header(default=None),
):
    user = get_current_user(db=db, authorization=authorization)
    task = Task(title=payload.title, owner_id=user.id)

    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@app.get("/tasks", response_model=list[TaskOut])
def list_tasks(
        db: Session = Depends(get_db),
        authorization: str | None = Header(default=None),
):
    user = get_current_user(db=db, authorization=authorization)
    return (
        db.query(Task)
        .filter(Task.owner_id == user.id)
        .order_by(Task.id.asc())
        .all()
    )


@app.patch("/tasks/{task_id}", response_model=TaskOut)
def set_task_completed(
        task_id: int,
        completed: bool,
        db: Session = Depends(get_db),
        authorization: str | None = Header(default=None),
):
    user = get_current_user(db=db, authorization=authorization)

    task = (
        db.query(Task)
        .filter(Task.id == task_id, Task.owner_id == user.id)
        .first()
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task.completed = completed
    db.commit()
    db.refresh(task)
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(
        task_id: int,
        db: Session = Depends(get_db),
        authorization: str | None = Header(default=None),
):
    user = get_current_user(db=db, authorization=authorization)

    task = (
        db.query(Task)
        .filter(Task.id == task_id, Task.owner_id == user.id)
        .first()
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()
    return None
