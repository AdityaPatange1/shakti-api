from collections.abc import Sequence
from datetime import UTC, datetime
from typing import Any, Protocol
from uuid import uuid4

from pymongo import ASCENDING


class UserRepositoryProtocol(Protocol):
    async def create_user(self, name: str, email: str, api_key: str, scopes: Sequence[str]) -> dict[str, Any]: ...
    async def find_by_api_key(self, api_key: str) -> dict[str, Any] | None: ...
    async def list_users(self) -> list[dict[str, Any]]: ...


class EventRepositoryProtocol(Protocol):
    async def create_event(self, event_type: str, payload: dict[str, Any], tags: Sequence[str]) -> dict[str, Any]: ...


class MongoUserRepository(UserRepositoryProtocol):
    def __init__(self, db: Any) -> None:
        self.collection = db["users"]

    async def ensure_indexes(self) -> None:
        await self.collection.create_index([("api_key", ASCENDING)], unique=True)
        await self.collection.create_index([("email", ASCENDING)], unique=True)

    async def create_user(self, name: str, email: str, api_key: str, scopes: Sequence[str]) -> dict[str, Any]:
        now = datetime.now(UTC)
        user = {
            "_id": str(uuid4()),
            "name": name,
            "email": email,
            "api_key": api_key,
            "scopes": list(scopes),
            "is_active": True,
            "created_at": now,
        }
        await self.collection.insert_one(user)
        return user

    async def find_by_api_key(self, api_key: str) -> dict[str, Any] | None:
        return await self.collection.find_one({"api_key": api_key, "is_active": True})

    async def list_users(self) -> list[dict[str, Any]]:
        users: list[dict[str, Any]] = []
        async for user in self.collection.find({}, {"api_key": 0}).sort("created_at", ASCENDING):
            users.append(user)
        return users


class MongoEventRepository(EventRepositoryProtocol):
    def __init__(self, db: Any) -> None:
        self.collection = db["events"]

    async def ensure_indexes(self) -> None:
        await self.collection.create_index([("event_type", ASCENDING), ("created_at", ASCENDING)])

    async def create_event(self, event_type: str, payload: dict[str, Any], tags: Sequence[str]) -> dict[str, Any]:
        event = {
            "_id": str(uuid4()),
            "event_type": event_type,
            "payload": payload,
            "tags": list(tags),
            "created_at": datetime.now(UTC),
        }
        await self.collection.insert_one(event)
        return event


class InMemoryUserRepository(UserRepositoryProtocol):
    def __init__(self) -> None:
        self.users: dict[str, dict[str, Any]] = {}

    async def create_user(self, name: str, email: str, api_key: str, scopes: Sequence[str]) -> dict[str, Any]:
        user = {
            "_id": str(uuid4()),
            "name": name,
            "email": email,
            "api_key": api_key,
            "scopes": list(scopes),
            "is_active": True,
            "created_at": datetime.now(UTC),
        }
        self.users[user["_id"]] = user
        return user

    async def find_by_api_key(self, api_key: str) -> dict[str, Any] | None:
        for user in self.users.values():
            if user["api_key"] == api_key and user["is_active"]:
                return user
        return None

    async def list_users(self) -> list[dict[str, Any]]:
        return [
            {
                "_id": user["_id"],
                "name": user["name"],
                "email": user["email"],
                "scopes": user.get("scopes", []),
                "is_active": user["is_active"],
                "created_at": user["created_at"],
            }
            for user in sorted(self.users.values(), key=lambda u: u["created_at"])
        ]


class InMemoryEventRepository(EventRepositoryProtocol):
    def __init__(self) -> None:
        self.events: list[dict[str, Any]] = []

    async def create_event(self, event_type: str, payload: dict[str, Any], tags: Sequence[str]) -> dict[str, Any]:
        event = {
            "_id": str(uuid4()),
            "event_type": event_type,
            "payload": payload,
            "tags": list(tags),
            "created_at": datetime.now(UTC),
        }
        self.events.append(event)
        return event
