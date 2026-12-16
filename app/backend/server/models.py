"""SQLModel tables. No table holds a name, author, shift, time of day or asker (R1-18).
`name` exists only on hall, station, board and language; roles carry `label`."""
from datetime import date, datetime
from typing import Optional

from sqlalchemy import JSON, CheckConstraint, Column, UniqueConstraint
from sqlmodel import Field, SQLModel

from .db import UTCDateTime

STATUSES = ("current", "needs_update", "needs_replacement")
TOPICS = ("Places and materials", "How the work goes", "When something is wrong")
STATES = ("open", "closed", "printed")


def utc_col(nullable: bool = False) -> Column:
    return Column(UTCDateTime, nullable=nullable)


class Hall(SQLModel, table=True):
    __tablename__ = "hall"
    __table_args__ = (CheckConstraint("icon in ('chip','saw','sew','book','gift','gear')", name="ck_hall_icon"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True)
    icon: str


class Role(SQLModel, table=True):
    __tablename__ = "role"
    id: str = Field(primary_key=True)
    label: str
    can: str
    hall_id: Optional[int] = Field(default=None, foreign_key="hall.id")
    sort: int = 0


class StationRole(SQLModel, table=True):
    """A role that answers for stations. Station data only: nobody logs in as one (R1-17, R1-38)."""
    __tablename__ = "station_role"
    id: str = Field(primary_key=True)
    label: str
    sort: int = 0


class SessionRow(SQLModel, table=True):
    """A picked role. Token and role only: no name, no time of login (R1-18, R1-37)."""
    __tablename__ = "session"
    token: str = Field(primary_key=True)
    role_id: str = Field(foreign_key="role.id")


class Station(SQLModel, table=True):
    __tablename__ = "station"
    __table_args__ = (UniqueConstraint("hall_id", "name", name="uq_station_hall_name"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    hall_id: int = Field(foreign_key="hall.id")
    name: str
    responsible_role_id: Optional[str] = Field(default=None, foreign_key="station_role.id")


class Language(SQLModel, table=True):
    __tablename__ = "language"
    code: str = Field(primary_key=True)
    name: str
    sort: int = 0


class Worker(SQLModel, table=True):
    """An elf from the questionnaire. No name, hall, position or time column (R1-18, R1-19). `email` and
    `postal_address` are stored but never returned by any API (D-72)."""
    __tablename__ = "worker"
    __table_args__ = (
        CheckConstraint("years_experience between 0 and 99", name="ck_worker_years"),
        CheckConstraint("contact_by is null or contact_by in ('email','post')", name="ck_worker_contact_by"),
        CheckConstraint(
            "(contact_by is null and email is null and postal_address is null)"
            " or (coalesce(contact_by, '') = 'email' and email is not null and postal_address is null)"
            " or (coalesce(contact_by, '') = 'post' and postal_address is not null and email is null)",
            name="ck_worker_one_contact"),
    )
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(unique=True)
    experience_station_id: int = Field(foreign_key="station.id")
    years_experience: int
    language: str = Field(foreign_key="language.code")
    contact_by: Optional[str] = None
    email: Optional[str] = Field(default=None, unique=True)
    postal_address: Optional[str] = None
    preferred_station_id: Optional[int] = Field(default=None, foreign_key="station.id")


class Position(SQLModel, table=True):
    """A place at a station. Free while `worker_id` is null; an elf holds at most one (R1-46, R1-48)."""
    __tablename__ = "position"
    __table_args__ = (UniqueConstraint("station_id", "number", name="uq_position_station_number"),
                      CheckConstraint("number >= 1", name="ck_position_number"))
    id: Optional[int] = Field(default=None, primary_key=True)
    station_id: int = Field(foreign_key="station.id")
    number: int
    worker_id: Optional[int] = Field(default=None, foreign_key="worker.id", unique=True)


class Board(SQLModel, table=True):
    __tablename__ = "board"
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(unique=True)
    name: str


class Card(SQLModel, table=True):
    __tablename__ = "card"
    __table_args__ = (
        CheckConstraint("status in ('current','needs_update','needs_replacement')", name="ck_card_status"),
        CheckConstraint("revision >= 1", name="ck_card_revision"),
    )
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(unique=True)
    station_id: int = Field(foreign_key="station.id")
    board_id: int = Field(foreign_key="board.id")
    revision: int = 1
    status: str = "current"


class CardText(SQLModel, table=True):
    __tablename__ = "card_text"
    card_id: int = Field(foreign_key="card.id", primary_key=True)
    language: str = Field(foreign_key="language.code", primary_key=True)
    title: str
    steps: list = Field(sa_column=Column(JSON, nullable=False))


class ChangeRequest(SQLModel, table=True):
    __tablename__ = "change_request"
    id: Optional[int] = Field(default=None, primary_key=True)
    station_id: int = Field(foreign_key="station.id")
    board_id: int = Field(foreign_key="board.id")
    reason: str
    created_at: datetime = Field(sa_column=utc_col())
    closed_at: Optional[datetime] = Field(default=None, sa_column=utc_col(True))


class ChangeRequestCard(SQLModel, table=True):
    __tablename__ = "change_request_card"
    request_id: int = Field(foreign_key="change_request.id", primary_key=True)
    card_id: int = Field(foreign_key="card.id", primary_key=True)


class CardHistory(SQLModel, table=True):
    __tablename__ = "card_history"
    __table_args__ = (CheckConstraint("status in ('current','needs_update','needs_replacement')",
                                      name="ck_history_status"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    card_id: int = Field(foreign_key="card.id")
    revision: int
    status: str
    change_request_id: Optional[int] = Field(default=None, foreign_key="change_request.id")
    language: Optional[str] = Field(default=None, foreign_key="language.code")
    at: datetime = Field(sa_column=utc_col())


class NearMissNote(SQLModel, table=True):
    """Card, month and text only: no author, shift or time (R1-32)."""
    __tablename__ = "near_miss_note"
    __table_args__ = (CheckConstraint("length(month) = 7", name="ck_note_month"),)
    id: Optional[int] = Field(default=None, primary_key=True)
    card_id: int = Field(foreign_key="card.id")
    month: str
    text: str
    handled: bool = False


class GuideQuestion(SQLModel, table=True):
    __tablename__ = "guide_question"
    __table_args__ = (
        CheckConstraint("state in ('open','closed','printed')", name="ck_question_state"),
        CheckConstraint("(state = 'open') = (answer IS NULL)", name="ck_question_answer"),
        CheckConstraint("topic in ('Places and materials','How the work goes','When something is wrong')",
                        name="ck_question_topic"),
    )
    id: Optional[int] = Field(default=None, primary_key=True)
    station_id: int = Field(foreign_key="station.id")
    topic: str
    question: str
    answer: Optional[str] = None
    state: str = "open"
    checked_by_role_id: Optional[str] = Field(default=None, foreign_key="station_role.id")
    checked_at: Optional[date] = None


class GuideAskCount(SQLModel, table=True):
    __tablename__ = "guide_ask_count"
    hall_id: int = Field(foreign_key="hall.id", primary_key=True)
    month: str = Field(primary_key=True)
    new: int = 0
    repeat: int = 0


class GuideReviewTalk(SQLModel, table=True):
    __tablename__ = "guide_review_talk"
    station_id: int = Field(foreign_key="station.id", primary_key=True)
    season: str = Field(primary_key=True)
    changed: str = ""
    missing: str = ""
    wrong: str = ""
