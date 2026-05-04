from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import get_shakti_service
from app.models.api import AskRequest, KnowRequest, MoveRequest, ThinkRequest, UnderstandRequest
from app.security import build_api_key_guard
from app.services.shakti_service import ShaktiService

router = APIRouter(
    prefix="/shakti",
    tags=["shakti"],
    dependencies=[Depends(build_api_key_guard({"shakti:invoke"}))],
)


@router.post("/understand")
async def understand(payload: UnderstandRequest, service: ShaktiService = Depends(get_shakti_service)) -> dict:
    return await service.understand(payload)


@router.post("/think")
async def think(payload: ThinkRequest, service: ShaktiService = Depends(get_shakti_service)) -> dict:
    return await service.think(payload)


@router.post("/ask")
async def ask(payload: AskRequest, service: ShaktiService = Depends(get_shakti_service)) -> dict:
    return await service.ask(payload)


@router.post("/know")
async def know(payload: KnowRequest, service: ShaktiService = Depends(get_shakti_service)) -> dict:
    return await service.know(payload)


@router.post("/move")
async def move(payload: MoveRequest, service: ShaktiService = Depends(get_shakti_service)) -> dict:
    try:
        return await service.move(payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
