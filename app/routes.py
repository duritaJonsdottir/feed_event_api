"""Endpoints for feed events."""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import get_store
from app.schemas import FeedEvent, FeedEventCreate, FeedEventUpdate
from app.storage import FeedEventStore

router = APIRouter(prefix="/feed-events", tags=["feed-events"])


@router.post("", response_model=FeedEvent, status_code=status.HTTP_201_CREATED)
def create_feed_event(
    payload: FeedEventCreate, store: FeedEventStore = Depends(get_store)
) -> FeedEvent:
    """Record a new feed event."""
    return store.create(payload)


@router.get("", response_model=List[FeedEvent])
def list_feed_events(store: FeedEventStore = Depends(get_store)) -> List[FeedEvent]:
    """Return all recorded feed events."""
    return store.list_all()


@router.patch("/{event_id}", response_model=FeedEvent)
def update_feed_event(
    event_id: UUID,
    payload: FeedEventUpdate,
    store: FeedEventStore = Depends(get_store),
) -> FeedEvent:
    """Partially update a feed event by id. Only supplied fields change."""
    updated = store.update(event_id, payload)
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Feed event not found")
    return updated


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_feed_event(event_id: UUID, store: FeedEventStore = Depends(get_store)) -> None:
    """Remove a feed event by id."""
    deleted = store.delete(event_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Feed event not found")
