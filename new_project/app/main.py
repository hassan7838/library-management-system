"""FastAPI application entry point."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .config import DATABASE_PATH
from .database import create_schema
from .repository import LibraryRepository
from .routers import web, api

create_schema(DATABASE_PATH)
app = FastAPI(title="Campus Library Manager")
app.state.repository = LibraryRepository(DATABASE_PATH)
app.include_router(web.router)
app.include_router(api.router)
static_dir = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
