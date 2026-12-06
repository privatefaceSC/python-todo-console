from sqlalchemy.orm import Mapped

from .base import Base

class UserORM(Base):
    __tablename__ = "users"

    email: Mapped[str]
    hashed_password: Mapped[str]
