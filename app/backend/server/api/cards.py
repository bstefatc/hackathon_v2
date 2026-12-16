"""/api/stations/{sid}/cards/{code}, .../history, .../print. Read order: 404 station, hall scope 403,
404 card (D-25)."""
from fastapi import APIRouter, Depends, Request
from sqlmodel import Session

from ..auth import current_role
from ..clock import Clock, get_clock
from ..db import get_session, serialized_write
from ..domain import cards as domain
from ..domain.counts import waiting_lists
from ..domain.halls import check_hall_scope, get_station_or_404
from ..domain.roles import Policy
from ..models import Role
from ..schemas import ConfirmIn, RevisionIn

router = APIRouter(prefix="/api")


@router.get("/cards/waiting")
def get_waiting(role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_waiting()
    return waiting_lists(db)


def _locate(db: Session, role: Role, station_id: int, code: str):
    Policy(role).require_reader()
    station = get_station_or_404(db, station_id)
    check_hall_scope(role, station.hall_id)
    return station, domain.get_card_or_404(db, station, code)


@router.get("/stations/{station_id}/cards/{code}")
def get_card(station_id: int, code: str, role: Role = Depends(current_role), db: Session = Depends(get_session)):
    station, card = _locate(db, role, station_id, code)
    return domain.card_view(db, card, station, role)


@router.get("/stations/{station_id}/cards/{code}/history")
def get_history(station_id: int, code: str, role: Role = Depends(current_role),
                db: Session = Depends(get_session)):
    _, card = _locate(db, role, station_id, code)
    return domain.history(db, card)


@router.get("/stations/{station_id}/cards/{code}/print")
def get_print(station_id: int, code: str, lang: str = "en", role: Role = Depends(current_role),
              db: Session = Depends(get_session), clock: Clock = Depends(get_clock)):
    station, card = _locate(db, role, station_id, code)
    return domain.print_payload(db, card, station, lang, clock.now())


def _owned(db: Session, role: Role, station_id: int, code: str):
    """D-67: role 403, 404 station, hall scope 403, 404 card, 409 no responsible."""
    policy = Policy(role)
    policy.require_reader()
    station = get_station_or_404(db, station_id)
    policy.require_hall(station.hall_id)
    card = domain.get_card_or_404(db, station, code)
    policy.require_station_actor(station)
    return station, card


@router.post("/stations/{station_id}/cards/{code}/revision")
def post_revision(station_id: int, code: str, data: RevisionIn, request: Request, role: Role = Depends(current_role),
                  clock: Clock = Depends(get_clock)):
    Policy(role).require_reader()
    with serialized_write(request.app.state.engine) as db:
        station, card = _owned(db, role, station_id, code)
        domain.save_revision(db, card, station, data.steps, clock.now())
        return domain.card_view(db, card, station, role)


@router.post("/stations/{station_id}/cards/{code}/confirm")
def post_confirm(station_id: int, code: str, data: ConfirmIn, request: Request, role: Role = Depends(current_role),
                 clock: Clock = Depends(get_clock)):
    Policy(role).require_reader()
    with serialized_write(request.app.state.engine) as db:
        station, card = _owned(db, role, station_id, code)
        closed = domain.confirm_replacement(db, card, data.stop_card_removed, clock.now())
        return {"card": domain.card_view(db, card, station, role), "closed_requests": closed}
