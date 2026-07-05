from datetime import datetime
from enum import Enum

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Enum as SQLEnum
from sqlalchemy import Integer
from sqlalchemy import String

from app.db.database import Base


class AppointmentStatus(str, Enum):
    SCHEDULED = "scheduled"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)

    user_name = Column(
        String,
        nullable=False
    )

    workout_type = Column(
        String,
        nullable=False
    )

    appointment_time = Column(
        DateTime,
        nullable=False
    )

    status = Column(
        SQLEnum(AppointmentStatus),
        default=AppointmentStatus.SCHEDULED,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return (
            f"Appointment("
            f"id={self.id}, "
            f"user_name='{self.user_name}', "
            f"workout_type='{self.workout_type}', "
            f"appointment_time='{self.appointment_time}', "
            f"status='{self.status.value}', "
            f"created_at='{self.created_at}'"
            f")"
        )