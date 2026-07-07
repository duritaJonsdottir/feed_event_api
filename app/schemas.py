"""Pydantic request/response models for feed events.

Centralizing schemas here means validation rules (e.g. amountKg > 0) live in
exactly one place, and both routes.py and storage.py import from this single
source of truth.
"""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class FeedEventBase(BaseModel):
    """Fields shared by every feed event representation."""

    cageId: str = Field(..., min_length=1, description="Which cage the feed went to")
    feedType: str = Field(..., min_length=1, description="Feed label, e.g. '2mm' or '4mm'")
    amountKg: float = Field(..., gt=0, description="Amount of feed delivered, in kilograms")
    timestamp: datetime = Field(..., description="When the feeding happened")


class FeedEventCreate(FeedEventBase):
    """Payload accepted by POST /feed-events. The id is server-generated."""


class FeedEventUpdate(BaseModel):
    """Payload accepted by PATCH /feed-events/{id}. All fields optional."""

    cageId: Optional[str] = Field(None, min_length=1)
    feedType: Optional[str] = Field(None, min_length=1)
    amountKg: Optional[float] = Field(None, gt=0)
    timestamp: Optional[datetime] = None


class FeedEvent(FeedEventBase):
    """A feed event as stored and returned by the API."""

    id: UUID

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "5f1e6e2a-8b3a-4c1b-9b8f-5a8b2e6b8b30",
                "cageId": "cage-12",
                "feedType": "4mm",
                "amountKg": 12.5,
                "timestamp": "2026-07-07T08:30:00Z",
            }
        }
    )
