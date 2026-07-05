from langchain_openai import ChatOpenAI
from langchain.tools import tool

from app.models.escalation import TicketPriority
from app.db.database import SessionLocal
from app.services.escalation_service import EscalationService
from app.config import OPENAI_API_KEY

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model="gpt-4.1-mini",
    temperature=0
)


def classify_priority(issue: str) -> TicketPriority:
    prompt = f"""
You are an escalation triage assistant.

Classify the issue into exactly one category:

LOW:
- General inquiries
- Membership questions
- Trainer requests

MEDIUM:
- Persistent discomfort
- Non-urgent concerns
- Complaints requiring follow-up

HIGH:
- Severe pain
- Injury
- Dizziness
- Fainting
- Chest pain
- Medication-related concerns
- Any potentially serious health issue

Issue:
{issue}

Return ONLY one word:
LOW
MEDIUM
HIGH
"""

    response = llm.invoke(prompt)

    label = response.content.strip().upper()

    mapping = {
        "LOW": TicketPriority.LOW,
        "MEDIUM": TicketPriority.MEDIUM,
        "HIGH": TicketPriority.HIGH
    }

    return mapping.get(
        label,
        TicketPriority.MEDIUM
    )

@tool
def escalate_to_human(
    user_name: str,
    issue: str
) -> str:
    """
    Escalate issues involving injuries, pain,
    medical concerns, unresolved complaints,
    or whenever the user requests to speak
    with a human trainer or support representative.
    """

    db = SessionLocal()

    try:
        priority = classify_priority(issue)

        service = EscalationService(db)

        ticket = service.create_ticket(
            user_name=user_name,
            issue=issue,
            priority=priority
        )

        return (
            f"Your request has been escalated.\n"
            f"Ticket ID: {ticket.id}\n"
            f"Priority: {ticket.priority.value.upper()}\n"
            f"Status: {ticket.status.value.upper()}"
        )

    except Exception as e:
        return (
            "Unable to create escalation ticket. "
            f"Error: {str(e)}"
        )

    finally:
        db.close()