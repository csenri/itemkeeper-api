from sqlalchemy.orm import Mapped, mapped_column
from datetime import date
from typing import Optional
from app.database import Base


class Users(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    middle_name : Mapped[Optional[str]]
    surname: Mapped[str]
    email: Mapped[str]
    password: Mapped[str]
    date_of_birth: Mapped[date]


    def __repr__(self) -> str:
        return f"<{self.__tablename__}(id={self.id})>"



