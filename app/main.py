from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.routers.notes import router as NoteRouter
from app.config import settings
from app.database import create_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield

app = FastAPI(title="notes-crud-api", lifespan=lifespan)

app.include_router(NoteRouter)

@app.get("/health")
def health():
    return {
        "message": "server is healthy and running"
    }
