from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import TaskORM


class TaskRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_all(self, user_id: int) -> list[TaskORM]:
        return list(self.db.scalars(select(TaskORM).where(TaskORM.user_id == user_id).order_by(TaskORM.id)).all())

    def get_by_id(self, task_id: int, user_id: int) -> TaskORM | None:
        return self.db.scalars(select(TaskORM).where(TaskORM.id == task_id, TaskORM.user_id == user_id)).one_or_none()

    def create(self, title: str, priority: int, user_id: int) -> TaskORM:
        new_task_orm = TaskORM(title=title, user_id=user_id, priority=priority)
        self.db.add(new_task_orm)
        self.db.flush()
        return new_task_orm

    def delete(self, task: TaskORM) -> None:
        self.db.delete(task)

    def commit(self) -> None:
        self.db.commit()