"""Station guide printing and the January review (SG-07..SG-10). Sheets are payloads; nothing talks to a printer."""
from datetime import datetime

from sqlmodel import Session, select

from ..clock import iso_z
from ..errors import conflict, invalid
from ..models import GuideQuestion, GuideReviewTalk, Station, TOPICS
from .guide import question_out
from .halls import station_languages
from .privacy import names_person_time_or_shift
from .translate import TO_COME, lookup, print_text


def _station_questions(db: Session, station: Station, *states: str) -> list[GuideQuestion]:
    return list(db.exec(select(GuideQuestion).where(GuideQuestion.station_id == station.id,
                                                    GuideQuestion.state.in_(states))
                        .order_by(GuideQuestion.id)).all())


def sheet(db: Session, station: Station, question: GuideQuestion, now: datetime) -> dict:
    """D-81: the English block is the original; each other station language reads from the table."""
    out = question_out(db, question)
    blocks = []
    for lang in station_languages(db, station):
        if lang.code == "en":
            blocks.append({"language": "en", "language_name": lang.name, "question": out["question"],
                           "answer": out["answer"] or TO_COME, "kind": "original"})
            continue
        q, q_found = print_text(out["question"], lang.code)
        a, a_found = print_text(out["answer"] or "", lang.code)
        blocks.append({"language": lang.code, "language_name": lang.name, "question": q, "answer": a,
                       "kind": "machine" if (q_found or a_found) else "missing"})
    return {"question_id": question.id, "station_name": station.name, "topic": question.topic,
            "heading": question.question, "blocks": blocks,
            "checked_by": out["checked_by_role"]["label"] if out["checked_by_role"] else "",
            "checked_at": out["checked_at"], "printed_at": iso_z(now)}


def contents(db: Session, station: Station, now: datetime) -> dict:
    codes = [l.code for l in station_languages(db, station) if l.code != "en"]
    groups = []
    printed = _station_questions(db, station, "printed")
    for topic in TOPICS:
        items = []
        for q in (x for x in printed if x.topic == topic):
            translations = {c: found for c in codes if (found := lookup(q.question, c))}
            items.append({"question": q.question, "translations": translations})
        if items:
            groups.append({"topic": topic, "items": items})
    return {"station_name": station.name, "groups": groups, "printed_at": iso_z(now)}


def print_question(db: Session, station: Station, question: GuideQuestion, now: datetime) -> dict:
    """SG-07: only a closed question prints; it becomes printed."""
    if question.state != "closed":
        raise conflict("QUESTION_NOT_CLOSED", "Only a closed question can be printed.")
    question.state = "printed"
    db.add(question)
    db.flush()
    return {"sheets": [sheet(db, station, question, now)], "contents": contents(db, station, now),
            "message": "The sheet and the new contents page are printed. Put them in the station's binder "
                       "in place of the old ones."}


def print_binder(db: Session, station: Station, now: datetime) -> dict:
    """SG-08: every closed question becomes printed; every closed or printed sheet is returned."""
    todo = _station_questions(db, station, "closed", "printed")
    if not todo:
        raise conflict("GUIDE_EMPTY", "There is nothing to print: no question has an answer yet.")
    for q in todo:
        if q.state == "closed":
            q.state = "printed"
            db.add(q)
    db.flush()
    return {"sheets": [sheet(db, station, q, now) for q in todo], "contents": contents(db, station, now),
            "message": "The whole binder is printed: the contents and every sheet. Replace the old binder."}


def confirm(db: Session, station: Station, question: GuideQuestion, now: datetime) -> dict:
    """SG-09: a new check date; the state stays."""
    if question.state == "open":
        raise conflict("QUESTION_OPEN", "An open question has no answer to confirm.")
    question.checked_at = now.date()
    db.add(question)
    db.flush()
    return {"question": question_out(db, question),
            "message": '"%s": confirmed, new check date %s.' % (question.question, question.checked_at.isoformat())}


def remove(db: Session, question: GuideQuestion) -> dict:
    """SG-09: deletes the question; ask counts stay (D-41)."""
    if question.state == "open":
        raise conflict("QUESTION_OPEN", "An open question is not in the binder: answer it or leave it.")
    text = question.question
    db.delete(question)
    db.flush()
    return {"message": '"%s" is removed from the binder. It will not be in the next print.' % text}


def season_of(now: datetime) -> str:
    """UTC year of now, minus one before September."""
    return str(now.year - (1 if now.month < 9 else 0))


def read_talk(db: Session, station: Station, now: datetime) -> dict:
    season = season_of(now)
    row = db.get(GuideReviewTalk, (station.id, season))
    return {"season": season, "changed": row.changed if row else "", "missing": row.missing if row else "",
            "wrong": row.wrong if row else ""}


def save_talk(db: Session, station: Station, changed: str, missing: str, wrong: str, now: datetime) -> dict:
    """SG-10: one talk per station and season; saving replaces it."""
    changed, missing, wrong = changed.strip(), missing.strip(), wrong.strip()
    if not (changed or missing or wrong):
        raise invalid("TALK_EMPTY", "Write down at least one of the veteran's answers.")
    if any(names_person_time_or_shift(t) for t in (changed, missing, wrong)):
        raise invalid("TEXT_NAMES_PERSON_TIME_OR_SHIFT",
                      "Remove names, shifts and times: we record only the station.")
    season = season_of(now)
    row = db.get(GuideReviewTalk, (station.id, season))
    if row is None:
        row = GuideReviewTalk(station_id=station.id, season=season)
    row.changed, row.missing, row.wrong = changed, missing, wrong
    db.add(row)
    db.flush()
    return {"talk": read_talk(db, station, now), "message": "Talk saved."}
