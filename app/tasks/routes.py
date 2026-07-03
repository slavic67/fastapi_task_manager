from fastapi import APIRouter, Depends

from tasks.schema import TaskGetResponse, TaskPath
from tasks.service import TaskServiceDeps

router = APIRouter(prefix="/v1/tasks", tags=["Tasks"])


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
    return TaskGetResponse(id= res)