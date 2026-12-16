"""Engine, read sessions and the serialized write.

SQLite stores naive UTC; `UTCDateTime` re-attaches the UTC zone on read.
Every state change runs in `serialized_write(engine)`: one process-wide lock around a
`BEGIN IMMEDIATE` transaction, so the API behaves as one writer.
"""
import threading
from contextlib import contextmanager
from datetime import timezone

from fastapi import Request
from sqlalchemy import DateTime, create_engine, event
from sqlalchemy.types import TypeDecorator
from sqlmodel import Session

_WRITE_LOCK = threading.Lock()


class UTCDateTime(TypeDecorator):
    impl = DateTime
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return None
        if value.tzinfo is not None:
            value = value.astimezone(timezone.utc).replace(tzinfo=None)
        return value

    def process_result_value(self, value, dialect):
        if value is None:
            return None
        return value.replace(tzinfo=timezone.utc)


def make_engine(path: str):
    engine = create_engine("sqlite:///" + path, connect_args={"check_same_thread": False})

    @event.listens_for(engine, "connect")
    def _on_connect(dbapi_conn, _record):
        # The pysqlite recipe: take transaction control from the driver, so "begin" below decides.
        dbapi_conn.isolation_level = None
        cursor = dbapi_conn.cursor()
        # WAL: the auth dependency's read transaction stays open while a route writes; in the
        # default journal mode that reader would block the writer's commit.
        cursor.execute("PRAGMA journal_mode=WAL")
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.execute("PRAGMA busy_timeout=30000")
        cursor.close()

    @event.listens_for(engine, "begin")
    def _on_begin(conn):
        if conn.get_execution_options().get("immediate"):
            conn.exec_driver_sql("BEGIN IMMEDIATE")
        else:
            conn.exec_driver_sql("BEGIN")

    return engine


def get_session(request: Request):
    """Read-only dependency: a plain session on the app's engine."""
    with Session(request.app.state.engine) as session:
        yield session


@contextmanager
def serialized_write(engine):
    """Lock, BEGIN IMMEDIATE, yield a session, commit on success, roll back on error.
    Domain functions called inside never commit themselves."""
    with _WRITE_LOCK:
        conn = engine.connect().execution_options(immediate=True)
        session = Session(bind=conn)
        try:
            yield session
            session.commit()
        except BaseException:
            session.rollback()
            raise
        finally:
            session.close()
            conn.close()
