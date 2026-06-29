"""FastAPI entry point for the Career-Ops backend."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from career_ops_backend.api.routes import api_router
from career_ops_backend.config import settings
from career_ops_backend.database.init_db import init_db


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        debug=settings.debug,
    )
    app.include_router(api_router)

    local_resume_dir = Path(__file__).resolve().parent / "storage" / "resumes"
    local_resume_dir.mkdir(parents=True, exist_ok=True)
    app.mount(
        "/storage/resumes",
        StaticFiles(directory=str(local_resume_dir)),
        name="resume-storage",
    )

    @app.on_event("startup")
    def on_startup() -> None:
        init_db()

    return app


app = create_app()
