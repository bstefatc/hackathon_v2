"""Application factory. `uvicorn server.main:app` serves the API on one worker."""
import logging
import os
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI
from sqlmodel import SQLModel

from . import models  # noqa: F401  (registers the tables)
from .api import cards as cards_api
from .api import guide as guide_api
from .api import halls as halls_api
from .api import notes as notes_api
from .api import positions as positions_api
from .api import questionnaire as questionnaire_api
from .api import report as report_api
from .api import requests as requests_api
from .api import session as session_api
from .clock import Clock, SystemClock
from .config import db_path
from .db import make_engine
from .errors import install_handlers
from .logging_setup import configure_logging

logger = logging.getLogger("server")


def create_app(path: Optional[str] = None, clock: Optional[Clock] = None) -> FastAPI:
    database = path or db_path()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        configure_logging()
        SQLModel.metadata.create_all(app.state.engine)
        logger.info("server started, db %s", os.path.basename(database))
        yield

    # No /docs or /redoc: their pages load scripts from a CDN (R1-35).
    app = FastAPI(title="Station cards", lifespan=lifespan, docs_url=None, redoc_url=None,
                  openapi_url="/api/openapi.json")
    app.state.engine = make_engine(database)
    app.state.clock = clock or SystemClock()
    install_handlers(app)
    app.include_router(session_api.router)
    app.include_router(halls_api.router)
    app.include_router(guide_api.router)
    app.include_router(cards_api.router)
    app.include_router(requests_api.router)
    app.include_router(notes_api.router)
    app.include_router(positions_api.router)
    app.include_router(questionnaire_api.router)
    app.include_router(report_api.router)
    return app


app = create_app()
