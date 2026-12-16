"""/api/health, /api/roles, /api/session, /api/nav."""
import secrets

from fastapi import APIRouter, Depends, Request, Response
from sqlmodel import Session, select

from ..auth import current_role, current_session
from ..db import get_session, serialized_write
from ..domain.counts import nav_counts
from ..domain.roles import landing_for
from ..errors import AppError
from ..models import Hall, Role, SessionRow
from ..schemas import MeOut, NavOut, RoleOut, SessionCreate, SessionOut

router = APIRouter(prefix="/api")


def me_out(db: Session, role: Role) -> MeOut:
    hall = db.get(Hall, role.hall_id) if role.hall_id else None
    return MeOut(id=role.id, label=role.label, can=role.can,
                 hall_id=role.hall_id, hall_name=hall.name if hall else None, landing=landing_for(role.id))


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/roles", response_model=list[RoleOut])
def list_roles(db: Session = Depends(get_session)):
    return db.exec(select(Role).order_by(Role.sort)).all()


@router.post("/session", response_model=SessionOut)
def create_session(body: SessionCreate, request: Request):
    with serialized_write(request.app.state.engine) as db:
        role = db.get(Role, body.role_id)
        if role is None:
            raise AppError(404, "ROLE_NOT_FOUND", "No such role.")
        token = secrets.token_urlsafe(32)
        db.add(SessionRow(token=token, role_id=role.id))
        return SessionOut(token=token, role=me_out(db, role))


@router.get("/session", response_model=MeOut)
def get_me(role: Role = Depends(current_role), db: Session = Depends(get_session)):
    return me_out(db, role)


@router.delete("/session", status_code=204)
def delete_session(request: Request, row: SessionRow = Depends(current_session)):
    token = row.token
    with serialized_write(request.app.state.engine) as db:
        existing = db.get(SessionRow, token)
        if existing is not None:
            db.delete(existing)
    return Response(status_code=204)


@router.get("/nav", response_model=NavOut)
def nav(role: Role = Depends(current_role), db: Session = Depends(get_session)):
    return nav_counts(db, role)
