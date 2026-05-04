import secrets
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import Header, HTTPException, Request, status


def generate_api_key() -> str:
    return secrets.token_urlsafe(32)


async def require_admin_bootstrap(
    request: Request,
    x_admin_key: str | None = Header(default=None, alias="X-Admin-Key"),
) -> None:
    if x_admin_key != request.app.state.settings.admin_bootstrap_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid admin bootstrap key",
        )


def build_api_key_guard(required_scopes: set[str] | None = None) -> Callable[..., Awaitable[dict[str, Any]]]:
    async def require_api_key(
        request: Request,
        x_api_key: str | None = Header(default=None, alias="X-API-Key"),
    ) -> dict[str, Any]:
        if not x_api_key:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing API key")

        user = await request.app.state.user_repository.find_by_api_key(x_api_key)
        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")
        if required_scopes:
            user_scopes = set(user.get("scopes", []))
            if not required_scopes.issubset(user_scopes):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Insufficient scope for this endpoint",
                )
        return user

    return require_api_key
