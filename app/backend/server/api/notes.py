"""Near-miss notes (R1-32): #15 leave, #19 read, #20 mark handled. Leave order: 404 station, hall scope
403, 404 card, then the text rules. Read: 404 station, then 403 unless the caller may read (D-68)."""
from fastapi import APIRouter, Depends
from sqlmodel import Session

from ..auth import current_role
from ..clock import Clock, get_clock
from ..db import get_session, serialized_write
from ..domain import notes as domain
from ..domain.cards import get_card_or_404
from ..domain.halls import check_hall_scope, get_station_or_404
from ..domain.roles import Policy
from ..models import Hall, Role
from ..schemas import NoteIn
from fastapi import Request

router = APIRouter(prefix="/api")


@router.post("/stations/{station_id}/cards/{code}/notes", status_code=201)
def leave_note(station_id: int, code: str, body: NoteIn, request: Request, role: Role = Depends(current_role),
               clock: Clock = Depends(get_clock)):
    Policy(role).require_reader()
    with serialized_write(request.app.state.engine) as db:
        station = get_station_or_404(db, station_id)
        check_hall_scope(role, station.hall_id)
        card = get_card_or_404(db, station, code)
        return domain.leave_note(db, card, body.text, clock.now())


@router.get("/stations/{station_id}/notes")
def get_notes(station_id: int, role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_reader()
    station = get_station_or_404(db, station_id)
    domain.require_reader(role, station)
    return domain.list_notes(db, station, db.get(Hall, station.hall_id).name)


@router.post("/notes/{note_id}/handled")
def mark_handled(note_id: int, request: Request, role: Role = Depends(current_role)):
    Policy(role).require_reader()
    with serialized_write(request.app.state.engine) as db:
        note = domain.get_note_or_404(db, note_id)
        return domain.mark_handled(db, role, note)
