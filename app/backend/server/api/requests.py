"""GET and POST /api/requests (R1-05). Filing, reading and the form options: santa and electronics_technician (D-69)."""
from fastapi import APIRouter, Depends, Request
from sqlmodel import Session

from ..auth import current_role
from ..clock import Clock, get_clock
from ..db import get_session, serialized_write
from ..domain import requests as domain
from ..domain.roles import Policy
from ..models import Role
from ..schemas import RequestCreate

router = APIRouter(prefix="/api")


@router.get("/requests")
def list_requests(role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_requests()
    return domain.list_requests(db)


@router.get("/requests/options")
def request_options(role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_requests()
    return domain.request_options(db)


@router.post("/requests", status_code=201)
def file_request(data: RequestCreate, request: Request, role: Role = Depends(current_role),
                 clock: Clock = Depends(get_clock)):
    Policy(role).require_requests()
    with serialized_write(request.app.state.engine) as db:
        return domain.file_request(db, data.station_id, data.board_id, data.card_ids, data.reason, data.stop_card_hung, clock.now())
