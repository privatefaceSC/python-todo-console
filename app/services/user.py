from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from sqlalchemy.orm import Session

from app.repositories.user import UserRepository

ph = PasswordHasher()

class EmailAlreadyExists(Exception):
    """Проверка по email"""

class InvalidCredentials(Exception):
    """Неверный email или пароль"""


class UserServices:
    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)

    def register_user(self, email: str, password: str) -> int:
        if self.user_repository.get_by_email(email):
            raise EmailAlreadyExists(f"Пользователь с email {email} уже существует")
        password_hash = ph.hash(password)
        user_orm = self.user_repository.create(email=email, hashed_password=password_hash)
        self.user_repository.commit()
        return user_orm.id

    def login_user(self, email: str, password: str) -> int:
        user = self.user_repository.get_by_email(email)
        if not user:
            raise InvalidCredentials("Неверный email или пароль")
        try:
            ph.verify(user.hashed_password, password)
        except VerificationError:
            raise InvalidCredentials("Неверный email или пароль")
        return user.id


