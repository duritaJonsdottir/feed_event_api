"""In-memory storage for feeding events.

A simple dict-backed repository. Wrapped in a class so the persistence mechanism
could later be swapped for a JSON file or a real database without touching
route logic in routes.py.
"""

from typing import Dict, List, Optional
from uuid import UUID, uuid4

from app.schemas import FeedEvent, FeedEventCreate, FeedEventUpdate


class FeedEventStore:
    """A minimal in-memory repository for feed events."""

    def __init__(self) -> None:
        self._events: Dict[UUID, FeedEvent] = {}

    def create(self, payload: FeedEventCreate) -> FeedEvent:
        event_id = uuid4()
        event = FeedEvent(id=event_id, **payload.model_dump())
        self._events[event_id] = event
        return event

    def list_all(self) -> List[FeedEvent]:
        return list(self._events.values())

    def get(self, event_id: UUID) -> Optional[FeedEvent]:
        return self._events.get(event_id)

    def update(self, event_id: UUID, payload: FeedEventUpdate) -> Optional[FeedEvent]:
        existing = self._events.get(event_id)
        if existing is None:
            return None

        # Only overwrite fields the client actually sent.
        updates = payload.model_dump(exclude_unset=True)
        updated = existing.model_copy(update=updates)
        self._events[event_id] = updated
        return updated

    def delete(self, event_id: UUID) -> bool:
        if event_id in self._events:
            del self._events[event_id]
            return True
        return False


store = FeedEventStore()
