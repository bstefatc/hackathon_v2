"""The one injectable clock. Domain code takes `now` as a parameter; routers pass `clock.now()`."""
from datetime import datetime, timedelta, timezone
from typing import Protocol

from fastapi import Request


class Clock(Protocol):
    def now(self) -> datetime:  # aware, UTC
        ...


class SystemClock:
    def now(self) -> datetime:
        return datetime.now(timezone.utc)


class FrozenClock:
    def __init__(self, at: datetime):
        self._at = at

    def now(self) -> datetime:
        return self._at

    def advance(self, delta: timedelta) -> None:
        self._at = self._at + delta


def get_clock(request: Request) -> Clock:
    """FastAPI dependency; tests replace `app.state.clock`."""
    return request.app.state.clock


def month_of(dt: datetime) -> str:
    """UTC calendar month as YYYY-MM."""
    return dt.astimezone(timezone.utc).strftime("%Y-%m")


def iso_z(dt: datetime) -> str:
    """API timestamp: YYYY-MM-DDTHH:MM:SSZ."""
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
