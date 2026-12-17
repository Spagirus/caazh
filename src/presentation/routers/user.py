from typing import Annotated
from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Query, status

from src.application.service.user import UserService
from src.domain.enums import Grade
from src.presentation.schemas.user import UserResponse, UsersList


router = APIRouter(prefix="/users", tags=["users"], route_class=DishkaRoute)


@router.get("", status_code=status.HTTP_200_OK)
async def get_users(
    service: FromDishka[UserService],
    search: str | None = None,
    grade: Grade | None = None,
    is_student: bool | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> UsersList:
    dto = await service.get_users(
        limit=limit,
        offset=offset,
        search=search,
        grade=grade,
        is_student=is_student,
    )
    items = [UserResponse.model_validate(i) for i in dto.items]
    return UsersList(items=items, total=dto.total, limit=dto.limit, offset=dto.offset)


@router.get("/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(
    user_id: UUID,
    service: FromDishka[UserService],
) -> UserResponse:
    dto = await service.get_user(user_id)
    return UserResponse.model_validate(dto)
