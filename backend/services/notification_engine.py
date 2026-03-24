import logging
from sqlalchemy.orm import Session
from datetime import datetime

from ..models import Notification, NotificationStatusEnum
from ..schemas import NotificationCreate

logger = logging.getLogger("notification_engine")


def dispatch_notification(db: Session, payload: NotificationCreate) -> Notification:
    notification = Notification(
        user_id=payload.user_id,
        type=payload.type,
        title=payload.title,
        content=payload.content,
        priority=payload.priority,
        status=NotificationStatusEnum.unread,
        created_at=datetime.utcnow(),
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)
    logger.info("Dispatched notification %s to user %s", notification.id, str(payload.user_id))
    return notification


def get_user_notifications(db: Session, user_id: str, limit: int = 50):
    return db.query(Notification).filter(Notification.user_id == user_id).order_by(Notification.priority.desc(), Notification.created_at.desc()).limit(limit).all()
