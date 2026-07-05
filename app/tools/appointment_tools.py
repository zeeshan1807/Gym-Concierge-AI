from pathlib import Path
from datetime import datetime
from langchain.tools import tool

from app.db.database import SessionLocal
from app.services.appointment_service import AppointmentService

KNOWLEDGE_BASE_DIR = Path("knowledge_base")
VECTOR_STORE_DIR = Path("app/rag/vector_store")

@tool
def book_workout_session(
    user_name: str,
    workout_type: str,
    appointment_time: str
) -> str:
    """
    Book a workout session for a user.

    appointment_time should be in ISO format:
    YYYY-MM-DD HH:MM

    Example:
    2026-07-10 18:00
    """

    db = SessionLocal()

    try:
        
        appointment_dt = datetime.strptime(
            appointment_time,
            "%Y-%m-%d %H:%M"
        )

        if appointment_dt <= datetime.now():
            raise ValueError(
                "Appointments must be scheduled for a future date and time."
            )

        service = AppointmentService(db)

        appointment = service.book_appointment(
            user_name=user_name,
            workout_type=workout_type,
            appointment_time=appointment_dt
        )

        return (
            f"Workout session booked successfully.\n"
            f"Appointment ID: {appointment.id}\n"
            f"Workout Type: {appointment.workout_type}\n"
            f"Time: {appointment.appointment_time}"
        )

    except ValueError as e:
        return str(e)

    except Exception as e:
        return f"Failed to book appointment: {str(e)}"

    finally:
        db.close()


@tool
def cancel_workout_session(
    appointment_id: int
) -> str:
    """
    Cancel an existing workout session using the appointment ID.
    """

    db = SessionLocal()

    try:
        service = AppointmentService(db)

        appointment = service.cancel_appointment(
            appointment_id=appointment_id
        )

        if not appointment:
            return (
                f"No appointment found with ID "
                f"{appointment_id}."
            )

        return (
            f"Appointment {appointment.id} "
            f"has been cancelled successfully."
        )

    except Exception as e:
        return f"Failed to cancel appointment: {str(e)}"

    finally:
        db.close()