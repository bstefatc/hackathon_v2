"""/api/halls, /api/halls/{id}, /api/stations/{id}. Read check order: role, 404, hall scope (D-25)."""
from fastapi import APIRouter, Depends
from sqlmodel import Session

from ..auth import current_role
from ..db import get_session
from ..domain import halls as domain
from ..domain.roles import Policy
from ..models import Role

router = APIRouter(prefix="/api")


@router.get("/halls")
def list_halls(role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_halls_list()
    return domain.list_halls(db)


@router.get("/halls/{hall_id}")
def get_hall(hall_id: int, role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_reader()
    hall = domain.get_hall_or_404(db, hall_id)
    domain.check_hall_scope(role, hall.id)
    return domain.hall_detail(db, hall, role)


@router.get("/stations/{station_id}")
def get_station(station_id: int, role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_reader()
    station = domain.get_station_or_404(db, station_id)
    domain.check_hall_scope(role, station.hall_id)
    return domain.station_detail(db, station, role)
