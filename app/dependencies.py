"""Shared FastAPI dependencies."""

from app.storage import FeedEventStore, store


def get_store() -> FeedEventStore:
    """Provide the feed event store to route handlers.

    Routing through a dependency keeps the store swappable/overridable, e.g. for
    tests that want a fresh store per test instead of shared global state.
    """
    return store
