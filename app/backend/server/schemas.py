"""Request and response models shared by the routers."""
from typing import Optional

from pydantic import BaseModel


class RoleOut(BaseModel):
    id: str
    label: str
    can: str


class MeOut(BaseModel):
    id: str
    label: str
    can: str
    hall_id: Optional[int]
    hall_name: Optional[str]
    landing: str


class SessionCreate(BaseModel):
    role_id: str


class SessionOut(BaseModel):
    token: str
    role: MeOut


class NavOut(BaseModel):
    waiting_cards: Optional[int]
    open_requests: Optional[int]


class RequestCreate(BaseModel):
    """Ticks default to false and the text to empty so a missing value gets its domain code (D-34)."""
    station_id: int
    board_id: int
    card_ids: list[int] = []
    reason: str = ""
    stop_card_hung: bool = False


class RevisionIn(BaseModel):
    steps: dict[str, list[str]] = {}


class ConfirmIn(BaseModel):
    stop_card_removed: bool = False


class SelectIn(BaseModel):
    worker_id: int | None = None


class NoteIn(BaseModel):
    text: str = ""


class GuideQuestionIn(BaseModel):
    topic: str = ""
    question: str = ""


class AnswerIn(BaseModel):
    question: str = ""
    answer: str = ""
    checked_by_role: Optional[str] = None  # omitted: the station's role, else setup_technician (SG-06)
    read_back_confirmed: bool = False


class TalkIn(BaseModel):
    changed: str = ""
    missing: str = ""
    wrong: str = ""


class QuestionnaireIn(BaseModel):
    """All fields optional; the domain reports what is missing (D-83). `years` may be text or a number."""
    experience_station_id: int | None = None
    years: str | int | None = None
    language: str | None = None
    contact_by: str | None = None
    email: str | None = None
    postal_address: str | None = None
    preferred_station_id: int | None = None
