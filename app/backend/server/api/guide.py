"""Station guide reads: #22 list and search, #25 one question.
Order: 404 first, then the hall-scope 403 (D-25)."""
from typing import Optional

from fastapi import APIRouter, Depends, Request
from sqlmodel import Session

from ..auth import current_role
from ..clock import Clock, get_clock
from ..db import get_session, serialized_write
from ..domain import guide as domain
from ..domain import guide_print as printing
from ..domain.halls import check_hall_scope, get_station_or_404
from ..domain.roles import Policy
from ..models import Role
from ..schemas import AnswerIn, GuideQuestionIn, TalkIn

router = APIRouter(prefix="/api")


@router.get("/stations/{station_id}/guide")
def get_guide(station_id: int, q: Optional[str] = None, role: Role = Depends(current_role),
              db: Session = Depends(get_session)):
    Policy(role).require_reader()
    station = get_station_or_404(db, station_id)
    check_hall_scope(role, station.hall_id)
    return domain.station_guide(db, station, role, q)


@router.get("/guide/questions/{question_id}")
def get_question(question_id: int, role: Role = Depends(current_role), db: Session = Depends(get_session)):
    Policy(role).require_reader()
    question = domain.get_question_or_404(db, question_id)
    station = get_station_or_404(db, question.station_id)
    check_hall_scope(role, station.hall_id)
    return domain.question_detail(db, question, station)


@router.post("/stations/{station_id}/guide/questions", status_code=201)
def record_question(station_id: int, body: GuideQuestionIn, request: Request, role: Role = Depends(current_role),
                    clock: Clock = Depends(get_clock)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        station = get_station_or_404(db, station_id)
        domain.require_writer_for(role, station)
        return domain.record_question(db, station, body.topic, body.question, clock.now())


@router.put("/guide/questions/{question_id}/answer")
def save_answer(question_id: int, body: AnswerIn, request: Request, role: Role = Depends(current_role),
                clock: Clock = Depends(get_clock)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        question = domain.get_question_or_404(db, question_id)
        station = get_station_or_404(db, question.station_id)
        domain.require_writer_for(role, station)
        return domain.save_answer(db, station, question, body, clock.now())


@router.post("/guide/questions/{question_id}/shown")
def question_shown(question_id: int, request: Request, role: Role = Depends(current_role),
                   clock: Clock = Depends(get_clock)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        question = domain.get_question_or_404(db, question_id)
        station = get_station_or_404(db, question.station_id)
        domain.require_writer_for(role, station)
        return domain.show_sheet(db, station, question, clock.now())



@router.post("/guide/questions/{question_id}/print")
def print_question(question_id: int, request: Request, role: Role = Depends(current_role),
                   clock: Clock = Depends(get_clock)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        question = domain.get_question_or_404(db, question_id)
        station = get_station_or_404(db, question.station_id)
        domain.require_writer_for(role, station)
        return printing.print_question(db, station, question, clock.now())


@router.post("/stations/{station_id}/guide/print")
def print_binder(station_id: int, request: Request, role: Role = Depends(current_role),
                 clock: Clock = Depends(get_clock)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        station = get_station_or_404(db, station_id)
        domain.require_writer_for(role, station)
        return printing.print_binder(db, station, clock.now())


@router.post("/guide/questions/{question_id}/confirm")
def confirm_question(question_id: int, request: Request, role: Role = Depends(current_role),
                     clock: Clock = Depends(get_clock)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        question = domain.get_question_or_404(db, question_id)
        station = get_station_or_404(db, question.station_id)
        domain.require_writer_for(role, station)
        return printing.confirm(db, station, question, clock.now())


@router.delete("/guide/questions/{question_id}")
def remove_question(question_id: int, request: Request, role: Role = Depends(current_role)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        question = domain.get_question_or_404(db, question_id)
        station = get_station_or_404(db, question.station_id)
        domain.require_writer_for(role, station)
        return printing.remove(db, question)


@router.get("/stations/{station_id}/guide/talk")
def get_talk(station_id: int, role: Role = Depends(current_role), db: Session = Depends(get_session),
             clock: Clock = Depends(get_clock)):
    Policy(role).require_reader()
    station = get_station_or_404(db, station_id)
    check_hall_scope(role, station.hall_id)
    return printing.read_talk(db, station, clock.now())


@router.put("/stations/{station_id}/guide/talk")
def put_talk(station_id: int, body: TalkIn, request: Request, role: Role = Depends(current_role),
             clock: Clock = Depends(get_clock)):
    domain.require_writer(role)
    with serialized_write(request.app.state.engine) as db:
        station = get_station_or_404(db, station_id)
        domain.require_writer_for(role, station)
        return printing.save_talk(db, station, body.changed, body.missing, body.wrong, clock.now())
