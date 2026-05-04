from fastapi import APIRouter, Depends, Request, status

from app.models.api import ApiUserCreateRequest, ApiUserCreateResponse, ApiUserSummary
from app.security import generate_api_key, require_admin_bootstrap

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post(
    "/users",
    response_model=ApiUserCreateResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin_bootstrap)],
)
async def create_api_user(request: Request, payload: ApiUserCreateRequest) -> ApiUserCreateResponse:
    api_key = generate_api_key()
    user = await request.app.state.user_repository.create_user(
        name=payload.name,
        email=payload.email,
        api_key=api_key,
        scopes=payload.scopes,
    )
    return ApiUserCreateResponse(
        user_id=user["_id"],
        name=user["name"],
        email=user["email"],
        api_key=user["api_key"],
        scopes=user.get("scopes", []),
        created_at=user["created_at"],
    )


@router.get("/users", response_model=list[ApiUserSummary], dependencies=[Depends(require_admin_bootstrap)])
async def list_api_users(request: Request) -> list[ApiUserSummary]:
    users = await request.app.state.user_repository.list_users()
    return [
        ApiUserSummary(
            user_id=user["_id"],
            name=user["name"],
            email=user["email"],
            scopes=user.get("scopes", []),
            is_active=user["is_active"],
            created_at=user["created_at"],
        )
        for user in users
    ]
