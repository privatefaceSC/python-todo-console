from pydantic import BaseModel, ConfigDict


class TaskSchema(BaseModel):
    id: int
    title: str
    status: bool
    priority: int
    model_config = ConfigDict(from_attributes=True)
class TaskCreateSchema(BaseModel):
    title: str
    priority: int
class TaskUpdateSchema(BaseModel):
    title: str | None = None
    priority: int | None = None
    status: bool | None = None

class ChangesStatus(BaseModel):
    status: bool
