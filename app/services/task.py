from sqlalchemy.orm import Session

from app.repositories.task import TaskRepository
from app.schemas.task import TaskSchema, TaskCreateSchema, TaskUpdateSchema, ChangesStatus


class TaskNotFound(Exception):
    """Задача не найдена в БД"""

class TaskServices:
    def __init__(self, db: Session):
        self.task_repository = TaskRepository(db)

    def list_tasks(self, user_id: int) -> list[TaskSchema]:
        tasks_orm = self.task_repository.get_all(user_id=user_id)
        return [TaskSchema.model_validate(task_orm) for task_orm in tasks_orm]
    def create_task(self, task_create: TaskCreateSchema, user_id: int) -> TaskSchema:
        task_orm = self.task_repository.create(title=task_create.title, priority=task_create.priority, user_id=user_id)
        self.task_repository.commit()
        return TaskSchema.model_validate(task_orm)
    def update_task(self, task_id: int, task_update: TaskUpdateSchema, user_id: int) -> TaskSchema:
        task_for_update = self.task_repository.get_by_id(task_id=task_id, user_id=user_id)
        if not task_for_update:
            raise TaskNotFound(f"Задача с id {task_id} не найдена")

        if task_update.title is not None:
            task_for_update.title = task_update.title
        if task_update.priority is not None:
            task_for_update.priority = task_update.priority
        if task_update.status is not None:
            task_for_update.status = task_update.status

        self.task_repository.commit()
        return TaskSchema.model_validate(task_for_update)

    def change_status_task(self, task_id: int, status_task: ChangesStatus, user_id: int) -> None:
        task = self.task_repository.get_by_id(task_id=task_id, user_id=user_id)
        if not task:
            raise TaskNotFound(f"Задача с id {task_id} не найдена")
        task.status = status_task.status
        self.task_repository.commit()

    def delete_task(self, task_id: int, user_id: int) -> None:
        task = self.task_repository.get_by_id(task_id=task_id, user_id=user_id)
        if not task:
            raise TaskNotFound(f"Задача с id {task_id} не найдена")
        self.task_repository.delete(task=task)
        self.task_repository.commit()
