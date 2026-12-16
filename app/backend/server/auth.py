"""Session and role resolution from `Authorization: Bearer <token>`."""
from typing import Optional

from fastapi import Depends, Header
from sqlmodel import Session

from .db import get_session
from .errors import AppError, forbidden
from .models import Role, SessionRow


def _unauthenticated() -> AppError:
    return AppError(401, "UNAUTHENTICATED", "Pick a role first.")


def current_session(authorization: Optional[str] = Header(default=None),
                    db: Session = Depends(get_session)) -> SessionRow:
    if not authorization:
        raise _unauthenticated()
    parts = authorization.split(None, 1)
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise _unauthenticated()
    row = db.get(SessionRow, parts[1].strip())
    if row is None:
        raise _unauthenticated()
    return row


def current_role(row: SessionRow = Depends(current_session), db: Session = Depends(get_session)) -> Role:
    role = db.get(Role, row.role_id)
    if role is None:  # the role table is read-only and seeded; a stale session after a reseed
        raise _unauthenticated()
    return role


def require_roles(*role_ids: str):
    """Dependency factory: 403 FORBIDDEN_ROLE unless the session's role is one of `role_ids`."""

    def _check(role: Role = Depends(current_role)) -> Role:
        if role.id not in role_ids:
            raise forbidden()
        return role

    return _check
