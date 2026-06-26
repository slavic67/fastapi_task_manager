# GET Query rnd_from и rnd_to, возвращающий случайный int
# в этом диапазоне

from fastapi import APIRouter

from projects.schema import ProjectCreateRequest, ProjectCreateResponse

router = APIRouter(
    prefix="/projects"
)


@router.post("/", response_model=ProjectCreateResponse)
async def create_project(data: ProjectCreateRequest):

    print(data)
    return ProjectCreateResponse(
        id=1,
        name=data.name,
    )
