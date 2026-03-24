from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_db, get_current_user
from ..models import Classroom, Schedule, AccessLog
from ..schemas import ClassroomInDB, AccessLogInDB

router = APIRouter(prefix="/classrooms", tags=["classrooms"])


@router.get("/empty", response_model=list[ClassroomInDB])
def get_empty_classrooms(building: str | None = None, floor: int | None = None, min_capacity: int = 0, has_nfc_reader: bool | None = None, start_time: str | None = None, end_time: str | None = None, db: Session = Depends(get_db)):
    query = db.query(Classroom).filter(Classroom.capacity >= min_capacity)
    if building:
        query = query.filter(Classroom.building == building)
    if has_nfc_reader is not None:
        query = query.filter(Classroom.has_nfc_reader == has_nfc_reader)

    if start_time and end_time:
        from datetime import datetime
        start = datetime.fromisoformat(start_time)
        end = datetime.fromisoformat(end_time)
        busy = db.query(Schedule.classroom_id).filter(Schedule.start_time < end, Schedule.end_time > start)
        query = query.filter(~Classroom.id.in_(busy.subquery()))

    return query.order_by(Classroom.name).all()


@router.post("/{classroom_id}/nfc-unlock")
def request_nfc_unlock(classroom_id: str, user=Depends(get_current_user), db: Session = Depends(get_db)):
    classroom = db.query(Classroom).filter(Classroom.id == classroom_id).first()
    if not classroom:
        raise HTTPException(status_code=404, detail="Classroom not found")
    if not classroom.has_nfc_reader:
        raise HTTPException(status_code=400, detail="Classroom does not support NFC unlock")

    access_entry = AccessLog(user_id=user.id, classroom_id=classroom_id, action="unlock_request")
    db.add(access_entry)
    db.commit()
    db.refresh(access_entry)

    # placeholder for integration with door-controller
    return {"status": "pending", "classroom_id": classroom_id, "request_id": str(access_entry.id)}
