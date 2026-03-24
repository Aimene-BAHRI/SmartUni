from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, ConfigDict
from enum import Enum


class Role(str, Enum):
    student = "student"
    teacher = "teacher"
    staff = "staff"
    admin = "admin"


class ParkingStatus(str, Enum):
    free = "free"
    occupied = "occupied"
    reserved = "reserved"
    maintenance = "maintenance"


class NotificationStatus(str, Enum):
    unread = "unread"
    read = "read"
    archived = "archived"


class Token(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[str] = None
    role: Optional[Role] = None


class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: Role
    phone: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserInDB(UserBase):
    id: str
    model_config = ConfigDict(from_attributes=True)


class CourseBase(BaseModel):
    code: str
    name: str
    description: Optional[str] = None
    credits: Optional[int] = None


class CourseInDB(CourseBase):
    id: str
    teacher_id: str
    model_config = ConfigDict(from_attributes=True)


class ClassroomBase(BaseModel):
    name: str
    building: str
    capacity: int
    has_nfc_reader: bool = False
    location: Optional[str] = None


class ClassroomInDB(ClassroomBase):
    id: str
    model_config = ConfigDict(from_attributes=True)


class ScheduleBase(BaseModel):
    course_id: str
    classroom_id: str
    start_time: datetime
    end_time: datetime
    recurrence_rule: Optional[str] = None
    meta: Optional[dict] = None


class ScheduleInDB(ScheduleBase):
    id: str
    model_config = ConfigDict(from_attributes=True)


class ParkingSpotBase(BaseModel):
    location: str
    sensor_id: Optional[str] = None
    status: ParkingStatus = ParkingStatus.free
    level: Optional[int] = None
    zone: Optional[str] = None


class ParkingSpotInDB(ParkingSpotBase):
    id: str
    model_config = ConfigDict(from_attributes=True)


class AccessLogBase(BaseModel):
    user_id: str
    classroom_id: str
    action: str
    extra_data: Optional[dict] = None


class AccessLogInDB(AccessLogBase):
    id: str
    timestamp: datetime
    model_config = ConfigDict(from_attributes=True)


class NotificationCreate(BaseModel):
    user_id: str
    type: str
    title: str
    content: str
    priority: int = 5


class NotificationInDB(NotificationCreate):
    id: str
    status: NotificationStatus = NotificationStatus.unread
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
