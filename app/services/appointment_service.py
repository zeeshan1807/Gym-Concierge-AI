from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.appointment import (
    Appointment,
    AppointmentStatus
)


class AppointmentService:

    def __init__(self, db: Session):
        self.db = db

    def book_appointment(
        self,
        user_name: str,
        workout_type: str,
        appointment_time: datetime
    ) -> Appointment:
        """
        Create a new appointment.
        """

        existing = (
            self.db.query(Appointment)
            .filter(
                Appointment.user_name == user_name,
                Appointment.appointment_time == appointment_time,
                Appointment.status == AppointmentStatus.SCHEDULED
            )
            .first()
        )

        if existing:
            raise ValueError(
                "User already has an appointment scheduled at this time."
            )
        
        appointment = Appointment(
            user_name=user_name,
            workout_type=workout_type,
            appointment_time=appointment_time,
            status=AppointmentStatus.SCHEDULED
        )

        self.db.add(appointment)
        self.db.commit()
        self.db.refresh(appointment)
        print("APPOINTMENT DETAILS : ", appointment)

        return appointment

    def cancel_appointment(
        self,
        appointment_id: int
    ) -> Optional[Appointment]:
        """
        Cancel an appointment by updating its status.
        """

        appointment = (
            self.db.query(Appointment)
            .filter(Appointment.id == appointment_id)
            .first()
        )

        if not appointment:
            return None

        if appointment.status == AppointmentStatus.CANCELLED:
            return appointment

        appointment.status = AppointmentStatus.CANCELLED

        self.db.commit()
        self.db.refresh(appointment)

        print("APPOINTMENT DETAILS : ", appointment)

        return appointment

    def get_appointments_for_user(
        self,
        user_name: str
    ) -> List[Appointment]:
        """
        Retrieve all appointments for a user.
        """

        appointments = (
            self.db.query(Appointment)
            .filter(Appointment.user_name == user_name)
            .order_by(Appointment.appointment_time)
            .all()
        )

        return appointments