from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas import schemas
from app.db import crud
from app.db.database import get_db
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import Request

router = APIRouter()

@router.post("/users", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    return crud.create_user(db, user)

@router.get("/users", response_model=list[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_users(db, skip=skip, limit=limit)

@router.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.post("/auth/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Примитивная заглушка: ищем пользователя по username
    user = crud.get_user_by_username(db, form_data.username)
    if not user or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    # В реальном проекте нужно проверять пароль!
    return {"access_token": "fake-jwt-token", "token_type": "bearer", "user": {"id": user.id, "username": user.username, "email": user.email, "role": user.role}}

@router.get("/users/me")
def get_me(request: Request, db: Session = Depends(get_db)):
    # Примитивная заглушка: всегда возвращаем первого пользователя
    user = db.query(crud.models.User).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user.id, "username": user.username, "email": user.email, "role": user.role}