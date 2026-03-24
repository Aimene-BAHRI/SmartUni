from datetime import datetime
from sqlalchemy import (
    Column,
    String,
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    Text,
    JSON,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import enum
import uuid

Base = declarative_base()


class RoleEnum(str, enum.Enum):
    student = "student"
    teacher = "teacher"
    staff = "staff"
    admin = "admin"


class ParkingStatusEnum(str, enum.Enum):
    free = "free"
    occupied = "occupied"
    reserved = "reserved"
    maintenance = "maintenance"


class NotificationStatusEnum(str, enum.Enum):
    unread = "unread"
    read = "read"
    archived = "archived"


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=str(uuid.uuid4()))
    role = Column(Enum(RoleEnum), nullable=False)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password_hash = Column(String, nullable=False)
    phone = Column(String)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)

    courses = relationship("Course", back_populates="teacher")
    notifications = relationship("Notification", back_populates="user")
    access_logs = relationship("AccessLog", back_populates="user")


class Course(Base):
    __tablename__ = "courses"

    id = Column(String, primary_key=True, default=str(uuid.uuid4()))
    code = Column(String(32), nullable=False, unique=True)
    name = Column(String, nullable=False)
    teacher_id = Column(String, ForeignKey("users.id"), nullable=False)
    description = Column(Text)
    credits = Column(Integer)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)

    teacher = relationship("User", back_populates="courses")
    schedules = relationship("Schedule", back_populates="course")


class Classroom(Base):
    __tablename__ = "classrooms"

    id = Column(String, primary_key=True, default=str(uuid.uuid4()))
    name = Column(String, nullable=False)
    building = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False)
    has_nfc_reader = Column(Boolean, default=False)
    location = Column(String)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)

    schedules = relationship("Schedule", back_populates="classroom")
    access_logs = relationship("AccessLog", back_populates="classroom")


class Schedule(Base):
    __tablename__ = "schedules"

    id = Column(String, primary_key=True, default=str(uuid.uuid4()))
    course_id = Column(String, ForeignKey("courses.id"), nullable=False)
    classroom_id = Column(String, ForeignKey("classrooms.id"), nullable=False)
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    recurrence_rule = Column(Text)
    meta = Column(JSON)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)

    course = relationship("Course", back_populates="schedules")
    classroom = relationship("Classroom", back_populates="schedules")


class ParkingSpot(Base):
    __tablename__ = "parking_spots"

    id = Column(String, primary_key=True, default=str(uuid.uuid4()))
    location = Column(String, nullable=False)
    sensor_id = Column(String, unique=True)
    status = Column(Enum(ParkingStatusEnum), nullable=False, default=ParkingStatusEnum.free)
    level = Column(Integer)
    zone = Column(String)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)


class AccessLog(Base):
    __tablename__ = "access_logs"

    id = Column(String, primary_key=True, default=str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    classroom_id = Column(String, ForeignKey("classrooms.id"), nullable=False)
    timestamp = Column(DateTime(timezone=True), default=datetime.utcnow)
    action = Column(String(32), nullable=False)
    extra_data = Column(JSON)

    user = relationship("User", back_populates="access_logs")
    classroom = relationship("Classroom", back_populates="access_logs")


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(String, primary_key=True, default=str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    type = Column(String(32), nullable=False)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    priority = Column(Integer, nullable=False, default=5)
    status = Column(Enum(NotificationStatusEnum), nullable=False, default=NotificationStatusEnum.unread)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    delivered_at = Column(DateTime(timezone=True))
    expires_at = Column(DateTime(timezone=True))

    user = relationship("User", back_populates="notifications")
