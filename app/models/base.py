from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)
