"""Station guide read models (SG-01, SG-02, SG-03, SG-12, SG-13). Nothing here writes."""
from datetime import datetime
from typing import Optional

from sqlmodel import Session, select

from ..clock import month_of
from ..errors import conflict, forbidden, invalid, not_found
from ..models import GuideAskCount, GuideQuestion, Hall, Station, TOPICS
from .halls import role_ref, station_languages
from .privacy import names_person_time_or_shift
from .roles import STATION_ROLES


def get_question_or_404(db: Session, question_id: int) -> GuideQuestion:
    question = db.get(GuideQuestion, question_id)
    if question is None:
        raise not_found("QUESTION_NOT_FOUND", "question")
    return question


def can_write(role, station: Station) -> bool:
    """Only the hall responsible of the station's hall keeps the guide (SG-04..SG-10)."""
    return role.id == "hall_responsible" and role.hall_id == station.hall_id


def question_out(db: Session, question: GuideQuestion) -> dict:
    """D-82: flat, English only."""
    return {"id": question.id, "station_id": question.station_id, "topic": question.topic, "state": question.state,
            "question": question.question, "answer": question.answer,
            "checked_by_role": role_ref(db, question.checked_by_role_id),
            "checked_at": question.checked_at.isoformat() if question.checked_at else None}


def _matches(out: dict, words: list[str]) -> bool:
    haystack = ((out["question"] or "") + " " + (out["answer"] or "")).lower()
    return all(w in haystack for w in words)


def station_guide(db: Session, station: Station, role, q: Optional[str]) -> dict:
    """SG-03 (D-71): every word of `q` must occur in the English question or answer."""
    hall = db.get(Hall, station.hall_id)
    langs = station_languages(db, station)
    questions = db.exec(select(GuideQuestion).where(GuideQuestion.station_id == station.id)
                        .order_by(GuideQuestion.id)).all()
    outs = [question_out(db, x) for x in questions]
    words = (q or "").lower().split()
    if words:
        outs = [o for o in outs if _matches(o, words)]
    return {"station": {"id": station.id, "name": station.name, "hall": {"id": hall.id, "name": hall.name},
                        "languages": [{"code": l.code, "name": l.name} for l in langs],
                        "responsible_role": role_ref(db, station.responsible_role_id)},
            "can_write": can_write(role, station), "total": len(questions), "questions": outs}


def question_detail(db: Session, question: GuideQuestion, station: Station) -> dict:
    out = question_out(db, question)
    out["default_checked_by"] = station.responsible_role_id or "setup_technician"
    return out


MIN_QUESTION = 8
MIN_ANSWER = 5


def require_writer(role) -> None:
    """Role-level check, before the 404s: only the hall responsible writes (SG-04..SG-10)."""
    if role.id != "hall_responsible":
        raise forbidden()


def require_writer_for(role, station: Station) -> None:
    """Hall-scope check, after the 404s."""
    if not can_write(role, station):
        raise forbidden()


def _norm(text: str) -> str:
    return text.strip().lower()


def _duplicate(db: Session, station: Station, english: str, skip_id: Optional[int] = None) -> bool:
    rows = db.exec(select(GuideQuestion).where(GuideQuestion.station_id == station.id)).all()
    return any(r.id != skip_id and _norm(r.question) == _norm(english) for r in rows)


def _bump(db: Session, hall_id: int, now: datetime, column: str) -> None:
    month = month_of(now)
    row = db.get(GuideAskCount, (hall_id, month))
    if row is None:
        row = GuideAskCount(hall_id=hall_id, month=month, new=0, repeat=0)
        db.add(row)
    setattr(row, column, getattr(row, column) + 1)
    db.flush()


def record_question(db: Session, station: Station, topic: str, question_text: str, now: datetime) -> dict:
    """SG-05: errors in the order of the requirement; a refusal changes nothing."""
    text = (question_text or "").strip()
    if not text:
        raise invalid("QUESTION_EMPTY", "Write the question.")
    if len(text) < MIN_QUESTION:
        raise invalid("QUESTION_TOO_SHORT", "Describe the question (a few words at least).")
    if names_person_time_or_shift(text):
        raise invalid("TEXT_NAMES_PERSON_TIME_OR_SHIFT",
                      "Remove the name, shift or time: we record only the question itself.")
    if _duplicate(db, station, text):
        raise conflict("DUPLICATE_QUESTION", "This question is already in the binder. Find it with the search.")
    if topic not in TOPICS:
        raise invalid("INVALID_TOPIC", "Pick one of the three topics.")
    question = GuideQuestion(station_id=station.id, topic=topic, question=text, state="open")
    db.add(question)
    db.flush()
    _bump(db, station.hall_id, now, "new")
    return {"question": question_out(db, question),
            "message": "Recorded. The question waits for the veteran: take it in the batch at the end of the "
                       "shift, or at once together with the newcomer if they are standing without work."}


def save_answer(db: Session, station: Station, question: GuideQuestion, data, now: datetime) -> dict:
    """SG-06: errors in order; allowed from every state; a printed question returns to closed."""
    q_en, a_en = data.question.strip(), data.answer.strip()
    if len(q_en) < MIN_QUESTION:
        raise invalid("QUESTION_TOO_SHORT", "Describe the question in English (a few words at least).")
    if names_person_time_or_shift(q_en):
        raise invalid("TEXT_NAMES_PERSON_TIME_OR_SHIFT", "Remove the name, shift or time from the question.")
    if _duplicate(db, station, q_en, skip_id=question.id):
        raise conflict("DUPLICATE_QUESTION", "Another question in the binder already says this.")
    if len(a_en) < MIN_ANSWER:
        raise invalid("ANSWER_TOO_SHORT", "Enter the veteran's answer.")
    if names_person_time_or_shift(a_en):
        raise invalid("TEXT_NAMES_PERSON_TIME_OR_SHIFT", "Remove the name, shift or time from the answer.")
    if not data.read_back_confirmed:
        raise invalid("READ_BACK_REQUIRED",
                      "Tick that the answer was read back to the veteran and the veteran confirmed it.")
    checked_by = station.responsible_role_id or "setup_technician" if data.checked_by_role is None \
        else data.checked_by_role
    if checked_by not in STATION_ROLES:
        raise invalid("INVALID_ROLE", "Pick one of the five station roles.")
    question.question, question.answer = q_en, a_en
    question.state, question.checked_by_role_id = "closed", checked_by
    question.checked_at = now.date()
    db.add(question)
    db.flush()
    return {"question": question_out(db, question),
            "message": 'Answer saved. The question "%s" is closed: print the sheet and the new contents page.' % q_en}


def show_sheet(db: Session, station: Station, question: GuideQuestion, now: datetime) -> dict:
    """SG-04: one press adds one to the hall's repeat count for the UTC month."""
    if question.state != "printed":
        raise conflict("QUESTION_NOT_PRINTED", "Only a printed question is in the binder.")
    _bump(db, station.hall_id, now, "repeat")
    return {"topic": question.topic, "question": question.question,
            "message": 'Counted as "already in the binder". Show the newcomer the sheet "%s" under "%s".'
                       % (question.question, question.topic)}
