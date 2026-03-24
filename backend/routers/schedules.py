from datetime import datetime
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..dependencies import get_db, get_current_user
from ..models import Schedule, Classroom
from ..schemas import ScheduleInDB

router = APIRouter(prefix="/schedules", tags=["schedules"])


@router.get("/me", response_model=list[ScheduleInDB])
def get_my_schedule(start_time: datetime | None = None, end_time: datetime | None = None, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    # for simplicity, return schedules where user is the teacher; student enrollment model can be added later
    from ..models import Course
    query = db.query(Schedule).join(Course).filter(Course.teacher_id == current_user.id)
    if start_time:
        query = query.filter(Schedule.start_time >= start_time)
    if end_time:
        query = query.filter(Schedule.end_time <= end_time)
    return query.order_by(Schedule.start_time).all()


@router.get("/empty", response_model=list[Classroom])
def find_empty_classrooms(building: str | None = None, start_time: datetime = Query(...), end_time: datetime = Query(...), min_capacity: int = 0, db: Session = Depends(get_db)):
    sub = db.query(Schedule.classroom_id).filter(
        Schedule.start_time < end_time,
        Schedule.end_time > start_time,
    )
    query = db.query(Classroom).filter(Classroom.capacity >= min_capacity)
    if building:
        query = query.filter(Classroom.building == building)
    query = query.filter(~Classroom.id.in_(sub.subquery())).order_by(Classroom.name)
    return query.all()
