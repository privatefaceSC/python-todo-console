from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import UserORM


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, email: str, hashed_password: str) -> UserORM:
        user_new = UserORM(email=email, hashed_password=hashed_password)
        self.db.add(user_new)
        self.db.flush()
        return user_new
    def get_by_email(self, email: str) -> UserORM | None:
        return self.db.scalars(select(UserORM).where(UserORM.email == email)).one_or_none()

    def commit(self) -> None:
        self.db.commit()