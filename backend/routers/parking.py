from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_db, get_current_user
from ..services.parking_service import find_spots, update_spot_status
from ..schemas import ParkingSpotInDB, ParkingStatus
from ..models import ParkingStatusEnum, ParkingSpot

router = APIRouter(prefix="/parking", tags=["parking"])


@router.get("/spots", response_model=list[ParkingSpotInDB])
def get_parking_spots(status: ParkingStatus | None = None, zone: str | None = None, level: int | None = None, db: Session = Depends(get_db), user=Depends(get_current_user)):
    status_enum = ParkingStatusEnum(status.value) if status else None
    return find_spots(db, status_enum, zone, level)


@router.get("/spots/{spot_id}", response_model=ParkingSpotInDB)
def get_parking_spot(spot_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    spot = db.query(ParkingSpot).filter_by(id=spot_id).first()
    if not spot:
        raise HTTPException(status_code=404, detail="Parking spot not found")
    return spot


@router.post("/spots/{spot_id}/navigate")
def navigate_to_spot(spot_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # In a real system, this would call a routing service; now return URL placeholder.
    return {"spot_id": spot_id, "navigation_url": f"https://maps.example.com/route?dest={spot_id}"}


@router.post("/spots/{spot_id}/status")
def set_spot_status(spot_id: str, status: ParkingStatus, db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        spot = update_spot_status(db, spot_id, ParkingStatusEnum(status.value))
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return spot
