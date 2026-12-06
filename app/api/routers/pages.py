from fastapi import APIRouter
from fastapi.responses import FileResponse #это специальный класс в FastAPI (и Starlette), который нужен для того, чтобы отдавать клиенту файлы с диска.


router = APIRouter()

@router.get('/', response_class=FileResponse)
def get_main_page():
    return "app/templates/index.html"

@router.get("/tasks", response_class=FileResponse)
def tasks_page():
    return "app/templates/tasks.html"

@router.get("/registration", response_class=FileResponse)
def open_registration_page():
    return "app/templates/registration.html"

@router.get("/login", response_class=FileResponse)
def open_login_page():
    return "app/templates/login.html"
