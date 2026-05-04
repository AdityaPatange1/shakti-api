from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(UTC)


class Situation(BaseModel):
    situation_id: str = Field(description="Unique identifier for the situation")
    context: str = Field(description="General context of the situation")
    emotional_tone: str = Field(description="Dominant emotional tone")
    constraints: list[str] = Field(default_factory=list)
    entities: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class EventRecord(BaseModel):
    event_type: str
    payload: dict[str, Any]
    tags: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=utc_now)


class ApiUser(BaseModel):
    name: str
    email: str
    api_key: str
    is_active: bool = True
    created_at: datetime = Field(default_factory=utc_now)
