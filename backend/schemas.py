from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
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
    refresh_token: Optional[str]
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[str] = None
    role: Optional[Role] = None


class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: Role
    phone: Optional[str]


class UserCreate(UserBase):
    password: str


class UserInDB(UserBase):
    id: str

    class Config:
        orm_mode = True


class CourseBase(BaseModel):
    code: str
    name: str
    description: Optional[str]
    credits: Optional[int]


class CourseInDB(CourseBase):
    id: str
    teacher_id: str

    class Config:
        orm_mode = True


class ClassroomBase(BaseModel):
    name: str
    building: str
    capacity: int
    has_nfc_reader: bool = False
    location: Optional[str]


class ClassroomInDB(ClassroomBase):
    id: str

    class Config:
        orm_mode = True


class ScheduleBase(BaseModel):
    course_id: str
    classroom_id: str
    start_time: datetime
    end_time: datetime
    recurrence_rule: Optional[str]
    meta: Optional[dict] = None


class ScheduleInDB(ScheduleBase):
    id: str

    class Config:
        orm_mode = True


class ParkingSpotBase(BaseModel):
    location: str
    sensor_id: Optional[str]
    status: ParkingStatus = ParkingStatus.free
    level: Optional[int]
    zone: Optional[str]


class ParkingSpotInDB(ParkingSpotBase):
    id: str

    class Config:
        orm_mode = True


class AccessLogBase(BaseModel):
    user_id: str
    classroom_id: str
    action: str
    extra_data: Optional[dict] = None


class AccessLogInDB(AccessLogBase):
    id: str
    timestamp: datetime

    class Config:
        orm_mode = True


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

    class Config:
        orm_mode = True
