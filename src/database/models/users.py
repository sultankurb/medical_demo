from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from src.database.models import BaseORM


class UsersORM(BaseORM):
    __tablename__ = 'users'
    card_numbers: Mapped[str] = mapped_column(
        String(length=256),
        unique=True,
        index=True
    )
    first_name: Mapped[str] = mapped_column(
        String(length=256),
    )
    last_name: Mapped[str] = mapped_column(
        String(length=256),
    )
    password: Mapped[str] = mapped_column(
        String()
    )
    email: Mapped[str] = mapped_column(
        String(length=512),
        unique=True,
        nullable=True,
    )
    hospital: Mapped[str] = mapped_column(
        String(length=512),
    )