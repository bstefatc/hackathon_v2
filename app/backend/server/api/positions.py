"""#35 GET /api/stations/{sid}/positions. Order: role 403, 404, hall scope 403 (D-84). #36 select and #37 remove: role 403, 404 position, hall scope 403, then the domain checks."""
from fastapi import APIRouter, Depends, Request
from sqlmodel import Session

from ..auth import current_role
from ..clock import Clock, get_clock
from ..db import get_session, serialized_write
from ..domain import positions as domain
from ..domain.halls import check_hall_scope, get_station_or_404
from ..domain.roles import Policy
from ..models import Role
from ..schemas import SelectIn

router = APIRouter(prefix="/api")


@router.get("/stations/{station_id}/positions")
def get_positions(station_id: int, role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_reader()
    station = get_station_or_404(db, station_id)
    check_hall_scope(role, station.hall_id)
    return domain.positions_view(db, station, role)


@router.post("/positions/{position_id}/select")
def post_select(position_id: int, data: SelectIn, request: Request, role: Role = Depends(current_role),
                clock: Clock = Depends(get_clock)):
    Policy(role).require_reader()
    with serialized_write(request.app.state.engine) as db:
        position = domain.get_position_or_404(db, position_id)
        Policy(role).require_placer(get_station_or_404(db, position.station_id))
        return domain.select_elf(db, position, data.worker_id, role, clock.now())


@router.post("/positions/{position_id}/remove")
def post_remove(position_id: int, request: Request, role: Role = Depends(current_role)):
    Policy(role).require_remover()
    with serialized_write(request.app.state.engine) as db:
        position = domain.get_position_or_404(db, position_id)
        return domain.remove_elf(db, position, role)
