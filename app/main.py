"""Application entry point: creates the FastAPI app and wires up routes.
"""

from fastapi import FastAPI

from app.routes import router

app = FastAPI(
    title="GroAqua Feed Event API",
    description="A small REST API for recording feed events.",
    version="0.1.0",
)

app.include_router(router)


@app.get("/health", tags=["health"])
def health_check() -> dict:
    """Basic liveness check."""
    return {"status": "ok"}
