from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.db import db
from contextlib import asynccontextmanager
from app.routers import user, captain, maps, ride
from app.socket_events import sio
import socketio

@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.connect_to_database()
    yield
    await db.close_database_connection()

fastapi_app = FastAPI(lifespan=lifespan)

fastapi_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

fastapi_app.include_router(user.router)
fastapi_app.include_router(captain.router)
fastapi_app.include_router(maps.router)
fastapi_app.include_router(ride.router)

@fastapi_app.get("/")
async def root():
    return {"message": "Hello World"}

# Mount Socket.IO
# Note: In uvicorn, we will point to this 'app' object
app = socketio.ASGIApp(sio, other_asgi_app=fastapi_app)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
