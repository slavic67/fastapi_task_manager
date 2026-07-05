from typing import Annotated

from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.sql.functions import count

from app.core.db import DbSessionDeps
from app.tasks.models import Task


class TaskRepository:
    def __init__(self, session: DbSessionDeps):
        self.session = session

    async def get_by_id(self, task_id: int):
        return await self.session.get(Task, task_id)

    async def save(self, task: Task) -> Task:
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task

    async def search(self, offset: int=0, limit: int=20) -> tuple[list[Task], int]:
        count_query=select(count()).select_from(Task)
        total_result = await self.session.execute(count_query)
        total = total_result.scalar_one()

        query = (
            select(Task)
            .order_by(Task.id)
            .offset(offset)
            .limit(limit)
        )

        result = await self.session.execute(query)
        tasks = list(result.scalars().all())
        return tasks, total


def get_task_repository(session: DbSessionDeps):
    return TaskRepository(session)


TaskRepositoryDeps = Annotated[TaskRepository, Depends(get_task_repository)]
