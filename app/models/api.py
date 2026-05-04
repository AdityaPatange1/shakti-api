from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

from app.models.domain import Situation


class UnderstandRequest(BaseModel):
    situation: Situation
    prompt: str
    person: str
    place: str
    additional_parameters: dict[str, Any] = Field(default_factory=dict)


class ThinkRequest(BaseModel):
    situation: Situation
    thinking_depth: int = Field(default=3, ge=1, le=10)
    prompt: str


class AskRequest(BaseModel):
    consciousness: str
    question: str
    context: dict[str, Any] = Field(default_factory=dict)


class KnowRequest(BaseModel):
    event_type: str
    payload: dict[str, Any]
    tags: list[str] = Field(default_factory=list)


class MoveRequest(BaseModel):
    source: str
    destination: str
    nodes: list[str] = Field(default_factory=list)
    edges: list[tuple[str, str]] = Field(default_factory=list)
    stream_size: int = Field(default=25, ge=1, le=500)
    max_parallel_streams: int = Field(default=5, ge=1, le=25)


class ApiUserCreateRequest(BaseModel):
    name: str
    email: str
    scopes: list[str] = Field(default_factory=lambda: ["shakti:invoke"])


class ApiUserCreateResponse(BaseModel):
    user_id: str
    name: str
    email: str
    api_key: str
    scopes: list[str]
    created_at: datetime


class ApiUserSummary(BaseModel):
    user_id: str
    name: str
    email: str
    scopes: list[str]
    is_active: bool
    created_at: datetime
