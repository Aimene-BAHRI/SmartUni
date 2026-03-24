import logging
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError

from .config import get_settings
from .dependencies import get_db
from .models import Base
from .routers import schedules, parking, classrooms, notifications
from .websocket.manager import manager

settings = get_settings()

app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.debug else ["https://yourfrontend.example.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("smartuni")


@app.on_event("startup")
def on_startup():
    from .dependencies import engine

    Base.metadata.create_all(bind=engine)
    logger.info("Database tables ensured")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.websocket("/ws/updates")
async def websocket_updates(websocket: WebSocket, token: str = None):
    await websocket.accept()
    # token validation can be done with the same JWT helper from dependencies
    user_id = "anonymous"
    try:
        if token:
            from .dependencies import get_current_user
            # For websocket we need to parse token manually, simplified here
            # In production use JWT decode, verify, and look up user
            # This placeholder intentionally avoids sync crash
            user_id = token
        await manager.connect(websocket, user_id)
        while True:
            data = await websocket.receive_text()
            await websocket.send_json({"message": f"received {data}"})
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)


@app.exception_handler(SQLAlchemyError)
def sqlalchemy_exception_handler(request, exc):
    logger.exception("DB error: %s", exc)
    return {"detail": "Database error"}


app.include_router(schedules.router)
app.include_router(parking.router)
app.include_router(classrooms.router)
app.include_router(notifications.router)
