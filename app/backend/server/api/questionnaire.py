"""#38 GET /api/questionnaire, #39 POST /api/questionnaire: seasonal_elf and santa (D-77)."""
from fastapi import APIRouter, Depends, Request
from sqlmodel import Session

from ..auth import current_role
from ..db import get_session, serialized_write
from ..domain import questionnaire as domain
from ..domain.roles import Policy
from ..models import Role
from ..schemas import QuestionnaireIn

router = APIRouter(prefix="/api")


@router.get("/questionnaire")
def get_questionnaire(role: Role = Depends(current_role), db: Session = Depends(get_session)):
    return domain.questionnaire_view(db, role)


@router.post("/questionnaire", status_code=201)
def post_questionnaire(data: QuestionnaireIn, request: Request, role: Role = Depends(current_role)):
    Policy(role).require_questionnaire()
    with serialized_write(request.app.state.engine) as db:
        return domain.submit_answer(db, data)
