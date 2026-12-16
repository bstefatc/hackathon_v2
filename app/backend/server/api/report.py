"""GET /api/report (santa only)."""
from datetime import datetime

from fastapi import APIRouter, Depends
from sqlmodel import Session

from ..auth import current_role
from ..clock import get_clock
from ..db import get_session
from ..domain.report import build_report
from ..domain.roles import Policy
from ..models import Role

router = APIRouter(prefix="/api")


@router.get("/report")
def get_report(role: Role = Depends(current_role), db: Session = Depends(get_session), clock=Depends(get_clock)):
    Policy(role).require_report()
    return build_report(db, clock.now())
