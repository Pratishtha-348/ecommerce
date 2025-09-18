import os
import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from typing import Generator
from sqlalchemy.orm import Session
from app.config import settings


# Read DB URL from settings but create the engine lazily so importing this
# module doesn't require the DB driver (e.g., psycopg2) to be installed.
DATABASE_URL = settings.database_url

# Will be initialized on first use
engine = None
SessionLocal = None
Base = declarative_base()


def _init_engine_and_session():
    global engine, SessionLocal
    if engine is None:
        # create_engine will import the DB driver; do it only when needed
        engine = create_engine(DATABASE_URL, pool_pre_ping=True)
        SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


def get_session() -> Generator[Session, None, None]:
    _init_engine_and_session()
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()