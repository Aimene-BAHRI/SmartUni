from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_db, get_current_user
from ..services.notification_engine import dispatch_notification, get_user_notifications
from ..models import Notification
from ..schemas import NotificationCreate, NotificationInDB, NotificationStatus

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("/", response_model=list[NotificationInDB])
def list_notifications(limit: int = 50, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return get_user_notifications(db, user.id, limit)


@router.post("/", response_model=NotificationInDB)
def create_notification(payload: NotificationCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # Only admin/staff should send notifications in production
    return dispatch_notification(db, payload)


@router.post("/{notification_id}/mark-read")
def mark_read(notification_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    notification = db.query(Notification).filter(Notification.id == notification_id, Notification.user_id == user.id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    notification.status = NotificationStatus.read
    db.commit()
    db.refresh(notification)
    return notification


@router.post("/mark-all-read")
def mark_all_read(db: Session = Depends(get_db), user=Depends(get_current_user)):
    db.query(Notification).filter(Notification.user_id == user.id, Notification.status == NotificationStatus.unread).update({"status": NotificationStatus.read})
    db.commit()
    return {"status": "ok"}
