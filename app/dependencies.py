from fastapi import Request

from app.services.shakti_service import ShaktiService


def get_shakti_service(request: Request) -> ShaktiService:
    return request.app.state.shakti_service
