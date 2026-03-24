import logging
from sqlalchemy.orm import Session
from ..models import ParkingSpot, ParkingStatusEnum

logger = logging.getLogger("parking_service")


def update_spot_status(db: Session, spot_id: str, status: ParkingStatusEnum):
    spot = db.query(ParkingSpot).filter(ParkingSpot.id == spot_id).first()
    if not spot:
        raise ValueError("Parking spot not found")
    spot.status = status
    db.commit()
    db.refresh(spot)
    logger.info("Updated parking spot %s to %s", spot_id, status.value)
    return spot


def find_spots(db: Session, status=None, zone=None, level=None):
    query = db.query(ParkingSpot)
    if status:
        query = query.filter(ParkingSpot.status == status)
    if zone:
        query = query.filter(ParkingSpot.zone == zone)
    if level is not None:
        query = query.filter(ParkingSpot.level == level)
    return query.order_by(ParkingSpot.updated_at.desc()).all()
