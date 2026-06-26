from fastapi import HTTPException
from pydantic import BaseModel, Field, model_validator


class ProjectCreateRequest(BaseModel):
    key: str
    name: str
    description: str | None = None