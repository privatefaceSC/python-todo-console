from sqlalchemy.orm import Session


from app.cache.redis import CacheRedis
from app.core.config import get_settings
from app.repositories.task import TaskRepository
from app.schemas.task import TaskSchema, TaskCreateSchema, TaskUpdateSchema, ChangesStatus

settings = get_settings()
class TaskNotFound(Exception):
    """Задача не найдена в БД"""

class TaskServices:
    def __init__(
        self,
        db: Session
    ):
        self.task_repository = TaskRepository(db)
        self.cache = CacheRedis(settings.REDIS_URL, settings.CACHE_TTL_SECONDS)

    def list_tasks(self, user_id: int) -> list[TaskSchema]:
        cached_tasks = self.cache.get(settings.CACHE_TASK_KEY, user_id)
        if cached_tasks is not None:
            return [TaskSchema.model_validate(task) for task in cached_tasks]
        
        tasks_orm = self.task_repository.get_all(user_id=user_id)
        task_read = [TaskSchema.model_validate(task_orm) for task_orm in tasks_orm]
        tasks_for_cache = [task.model_dump() for task in task_read]
        self.cache.set(settings.CACHE_TASK_KEY, tasks_for_cache, user_id)
        return task_read

    def create_task(self, task_create: TaskCreateSchema, user_id: int) -> TaskSchema:
        self.cache.delete(settings.CACHE_TASK_KEY, user_id)
        task_orm = self.task_repository.create(title=task_create.title, priority=task_create.priority, user_id=user_id)
        self.task_repository.commit()

        return TaskSchema.model_validate(task_orm)
    def update_task(self, task_id: int, task_update: TaskUpdateSchema, user_id: int) -> TaskSchema:
        self.cache.delete(settings.CACHE_TASK_KEY, user_id)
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
        self.cache.delete(settings.CACHE_TASK_KEY, user_id)
        task = self.task_repository.get_by_id(task_id=task_id, user_id=user_id)
        if not task:
            raise TaskNotFound(f"Задача с id {task_id} не найдена")
        task.status = status_task.status
        self.task_repository.commit()

    def delete_task(self, task_id: int, user_id: int) -> None:
        self.cache.delete(settings.CACHE_TASK_KEY, user_id)
        task = self.task_repository.get_by_id(task_id=task_id, user_id=user_id)
        if not task:
            raise TaskNotFound(f"Задача с id {task_id} не найдена")
        self.task_repository.delete(task=task)
        self.task_repository.commit()
