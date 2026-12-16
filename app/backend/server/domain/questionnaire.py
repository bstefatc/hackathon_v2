"""The pre-season questionnaire (R1-41, R1-42, R1-44, R1-52, R1-56; D-72, D-77, D-83, D-87).
Each answer creates a free elf. The email and the postal address are stored and never returned."""
import re

from sqlmodel import Session, func, select

from ..errors import AppError, conflict, invalid, not_found
from ..models import Hall, Language, Station, Worker
from .roles import Policy

LANGUAGES = ("en", "pl", "uk", "fr")
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
YEARS_RE = re.compile(r"^\d{1,2}$")

EMAIL_INVALID = "Write a valid email, like elf@npe.example."
POSTAL_INVALID = ("Write your full postal address: house or number, street, village or town, and postcode, "
                  "on separate lines or with commas.")


def _blank(value) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def questionnaire_view(db: Session, role) -> dict:
    Policy(role).require_questionnaire()
    halls = []
    for hall in db.exec(select(Hall).order_by(Hall.id)).all():
        stations = db.exec(select(Station).where(Station.hall_id == hall.id).order_by(Station.id)).all()
        halls.append({"id": hall.id, "name": hall.name, "stations": [{"id": s.id, "name": s.name} for s in stations]})
    languages = db.exec(select(Language).order_by(Language.sort)).all()
    answers = None
    if role.id == "santa":
        answers = db.exec(select(func.count()).select_from(Worker).where(Worker.contact_by.is_not(None))).one()
    return {"halls": halls, "languages": [{"code": l.code, "name": l.name} for l in languages], "answers": answers}


def validate_email(email: str) -> str:
    """The trimmed, lower-cased email, or 422 EMAIL_INVALID."""
    value = email.strip()
    if not EMAIL_RE.match(value):
        raise invalid("EMAIL_INVALID", EMAIL_INVALID)
    return value.lower()


def validate_postal_address(address: str) -> str:
    """The trimmed address, or 422 POSTAL_ADDRESS_INVALID: 10+ characters, a digit, two or more parts."""
    value = address.strip()
    parts = [p for p in re.split(r"[\n\r,]+", value) if p.strip()]
    if len(value) < 10 or not any(c.isdigit() for c in value) or len(parts) < 2:
        raise invalid("POSTAL_ADDRESS_INVALID", POSTAL_INVALID)
    return value


def next_code(db: Session) -> str:
    largest = 1000
    for code in db.exec(select(Worker.code)).all():
        match = re.search(r"(\d+)$", code or "")
        if match:
            largest = max(largest, int(match.group(1)))
    return "ELF-%d" % (largest + 1)


def submit_answer(db: Session, body) -> dict:
    """Create the free elf. Order (D-83): mismatched contact field 422, unknown station 404, then the
    field rules, then the email check. Runs inside `serialized_write`."""
    contact_by = body.contact_by.strip() if isinstance(body.contact_by, str) else None
    email_given, address_given = not _blank(body.email), not _blank(body.postal_address)
    if (contact_by == "post" and email_given) or (contact_by == "email" and address_given):
        raise invalid("VALIDATION_ERROR", "Send only the field for the way you chose.")
    for station_id in (body.experience_station_id, body.preferred_station_id):
        if station_id is not None and db.get(Station, station_id) is None:
            raise not_found("STATION_NOT_FOUND", "station")
    if body.experience_station_id is None:
        raise invalid("STATION_REQUIRED", "Choose the station you have most experience with.")
    years = "" if body.years is None else str(body.years).strip()
    if not YEARS_RE.match(years):
        raise invalid("YEARS_INVALID", "Years of experience is a whole number, from 0 to 99.")
    if body.language not in LANGUAGES:
        raise invalid("LANGUAGE_REQUIRED", "Choose the language you read best.")
    if contact_by not in ("email", "post"):
        raise invalid("CONTACT_METHOD_REQUIRED",
                      "Choose how your working details should reach you: by email or by post.")
    email = address = None
    if contact_by == "email":
        email = validate_email(body.email or "")
        if db.exec(select(Worker).where(Worker.email == email)).first() is not None:
            raise conflict("EMAIL_TAKEN", "This email has already filled in the questionnaire.")
    else:
        address = validate_postal_address(body.postal_address or "")
    worker = Worker(code=next_code(db), experience_station_id=body.experience_station_id,
                    years_experience=int(years), language=body.language, contact_by=contact_by, email=email,
                    postal_address=address, preferred_station_id=body.preferred_station_id)
    db.add(worker)
    db.flush()
    return {"code": worker.code, "contact_by": contact_by}
