from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from app.routers import auth, dashboard
from contextlib import asynccontextmanager
from app.database import engine, SQLModel

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup if they don't exist
    # In production, use Alembic migrations instead
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth.router)
app.include_router(dashboard.router)

@app.get("/")
async def root(request: Request):
    return RedirectResponse(url="/login")
