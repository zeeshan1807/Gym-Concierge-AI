from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.escalation import (
    EscalationTicket,
    TicketPriority,
    TicketStatus
)


class EscalationService:

    def __init__(self, db: Session):
        self.db = db

    def create_ticket(
        self,
        user_name: str,
        issue: str,
        priority: TicketPriority = TicketPriority.MEDIUM
    ) -> EscalationTicket:
        """
        Create a new escalation ticket.
        """

        ticket = EscalationTicket(
            user_name=user_name,
            issue=issue,
            priority=priority,
            status=TicketStatus.OPEN
        )

        self.db.add(ticket)
        self.db.commit()
        self.db.refresh(ticket)

        return ticket

    def get_ticket_by_id(
        self,
        ticket_id: int
    ) -> Optional[EscalationTicket]:
        """
        Retrieve a ticket by its ID.
        """

        return (
            self.db.query(EscalationTicket)
            .filter(EscalationTicket.id == ticket_id)
            .first()
        )

    def get_tickets_for_user(
        self,
        user_name: str
    ) -> List[EscalationTicket]:
        """
        Retrieve all tickets for a user.
        """

        return (
            self.db.query(EscalationTicket)
            .filter(EscalationTicket.user_name == user_name)
            .order_by(EscalationTicket.created_at.desc())
            .all()
        )

    def determine_priority(issue: str) -> TicketPriority:
        issue = issue.lower()

        high_priority_keywords = [
            "chest pain",
            "fainted",
            "injury",
            "severe pain",
            "bleeding",
            "emergency"
        ]

        if any(keyword in issue for keyword in high_priority_keywords):
            return TicketPriority.HIGH

        return TicketPriority.MEDIUM