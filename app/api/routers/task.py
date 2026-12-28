from fastapi import HTTPException

from fastapi import APIRouter, status, Depends

from app.api.dependencies import get_task_service, get_current_user_id
from app.schemas.task import TaskCreateSchema, TaskSchema, ChangesStatus, TaskUpdateSchema
from app.services.task import TaskServices, TaskNotFound

router = APIRouter()


@router.get("/load/tasks", response_model=list[TaskSchema])
def load_tasks(task_service: TaskServices = Depends(get_task_service), user_id: int = Depends(get_current_user_id)):
    return task_service.list_tasks(user_id=user_id)

@router.post("/add/tasks", status_code=status.HTTP_201_CREATED)
def add_tasks(task: TaskCreateSchema, task_service: TaskServices = Depends(get_task_service), user_id: int = Depends(get_current_user_id)):
    return task_service.create_task(task_create=task, user_id=user_id)

@router.delete("/delete/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, task_service: TaskServices = Depends(get_task_service), user_id: int = Depends(get_current_user_id)):
    try:
        task_service.delete_task(task_id=task_id, user_id=user_id)
    except TaskNotFound as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.patch("/rename/task/{task_id}")
def rename_task(task_id: int, task: TaskUpdateSchema, task_service: TaskServices = Depends(get_task_service), user_id: int = Depends(get_current_user_id)):
    ...

@router.patch("/change/status/tasks/{task_id}")
def change_status(task_id: int, status_task: ChangesStatus, task_service: TaskServices = Depends(get_task_service), user_id: int = Depends(get_current_user_id)):
    try:
        task_service.change_status_task(task_id=task_id, status_task=status_task, user_id=user_id)
    except TaskNotFound as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))