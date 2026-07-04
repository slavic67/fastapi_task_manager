import logging

from fastapi import APIRouter, Depends, HTTPException

from app.core.settings import SettingsDeps
from .schema import TaskGetResponse, TaskPath
from .service import TaskServiceDeps

router = APIRouter(prefix="/v1/tasks", tags=["Tasks"])
logger = logging.getLogger(__name__)


@router.get(
    "/{task_id}",
    response_model=TaskGetResponse,
    description="""Получает задачу по его id, если задачи нет, возвращает ошибку"""
)
def get_task(
        service: TaskServiceDeps,
        path: TaskPath = Depends()
):
    res = service.get(path.task_id)
    if not res:
        raise HTTPException(500, "Ошибка чтения ID")
    logger.info(f"ID : {res}", extra={"task_id": 1})
    return TaskGetResponse(id= res)