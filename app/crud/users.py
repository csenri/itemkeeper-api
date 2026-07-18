from sqlalchemy.orm import Session
from app.schemas.users import UserCreate, UserRead, UserUpdate
from app.models import Users



def create_user(db:Session, user: UserCreate):
    """
    Function gets in input the database session and user which belongs to class UserCreate
    """
    db_user = Users(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user(db:Session, user_id: int):
    return db.query(Users).filter(Users.id == user_id).first()



def update_user(db:Session, user_id: int, user: UserUpdate):
    """
    A user can only update email and password
    """
    db_user = db.query(Users).filter(Users.id == user_id).first()
    if db_user is None:
        return None
    db_user.email = user.email
    db_user.password = user.password
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db:Session):
    return db.query(Users).all()


def delete_user(db:Session, user_id: int):
    db_user = db.query(Users).filter(Users.id == user_id).first()
    if db_user is None:
        return None
    db.delete(db_user)
    db.commit()
    return db_user