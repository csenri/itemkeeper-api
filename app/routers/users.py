from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from typing import List
from app.schemas.users import UserCreate, UserRead, UserUpdate
from app.crud.users import create_user, get_user, update_user, get_users, delete_user
from fastapi import HTTPException


# every route that we define below belings to users
router = APIRouter(prefix="/users", tags=["users"])


@router.get("/",response_model=List[UserRead])
def read_users(db: Session = Depends(get_db)):
    users = get_users(db)
    return users

@router.get("/{user_id}",response_model=UserRead)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.post("/",response_model=UserRead)
def create_new_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = create_user(db=db, user=user)
    return db_user



@router.delete("/{user_id}",response_model=UserRead)
def remove_user(user_id: int, db: Session = Depends(get_db)):
    db_user = delete_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.patch("/{user_id}",response_model=UserRead)
def update_user_data(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    db_user = update_user(db, user_id=user_id, user=user)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user