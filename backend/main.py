import logging
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from .config import get_settings
from .models import Base
from .routers import auth, schedules, parking, classrooms, notifications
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
    user_id = "anonymous"
    if token:
        try:
            from jose import jwt as _jwt
            payload = _jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
            user_id = payload.get("sub", "anonymous")
        except Exception:
            await websocket.close(code=1008)
            return

    await manager.connect(websocket, user_id)
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_json({"message": f"received {data}"})
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)


@app.exception_handler(SQLAlchemyError)
def sqlalchemy_exception_handler(request, exc):
    logger.exception("DB error: %s", exc)
    return JSONResponse(status_code=500, content={"detail": "Database error"})


app.include_router(auth.router)
app.include_router(schedules.router)
app.include_router(parking.router)
app.include_router(classrooms.router)
app.include_router(notifications.router)
