from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes.meeting_routes import router as meeting_router
from storage.database import engine
from storage import models
from sqlmodel import SQLModel

@asynccontextmanager
async def lifespan(app:FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(
    title="Meetwise API",
    description="Backend API for the Meetwise AI Meeting Agent.",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "service": "meetwise-api"}

app.include_router(meeting_router,prefix="/api/auth",tags=["Auth"])
app.include_router(meeting_router,prefix="/api/meetings",tags=["Meetings"])