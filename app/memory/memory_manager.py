from langchain_core.messages import AIMessage
from langchain_core.messages import HumanMessage

from app.db.database import SessionLocal
from app.models.conversation import (
    ConversationLog,
    ConversationSummary
)
from app.memory.summarizer import update_summary


MAX_RECENT_MESSAGES = 8  # 4 turns


class MemoryManager:

    def __init__(self):
        self.db = SessionLocal()

    def get_context(self, session_id: str):

        summary_obj = (
            self.db.query(ConversationSummary)
            .filter(
                ConversationSummary.session_id == session_id
            )
            .first()
        )

        summary = (
            summary_obj.summary
            if summary_obj
            else ""
        )

        recent_logs = (
            self.db.query(ConversationLog)
            .filter(
                ConversationLog.session_id == session_id
            )
            .order_by(ConversationLog.created_at.desc())
            .limit(MAX_RECENT_MESSAGES)
            .all()
        )

        recent_logs.reverse()

        chat_history = []

        for log in recent_logs:
            if log.role == "user":
                chat_history.append(
                    HumanMessage(content=log.message)
                )
            else:
                chat_history.append(
                    AIMessage(content=log.message)
                )

        return {
            "summary": summary,
            "chat_history": chat_history
        }

    def save_interaction(
        self,
        session_id: str,
        user_message: str,
        assistant_message: str
    ):

        self.db.add(
            ConversationLog(
                session_id=session_id,
                role="user",
                message=user_message
            )
        )

        self.db.add(
            ConversationLog(
                session_id=session_id,
                role="assistant",
                message=assistant_message
            )
        )

        self.db.commit()

        self._compress_history(session_id)

    def _compress_history(self, session_id: str):

        logs = (
            self.db.query(ConversationLog)
            .filter(
                ConversationLog.session_id == session_id
            )
            .order_by(ConversationLog.created_at)
            .all()
        )

        if len(logs) <= MAX_RECENT_MESSAGES:
            return

        logs_to_summarize = logs[:-MAX_RECENT_MESSAGES]

        summary_text = "\n".join(
            [
                f"{log.role}: {log.message}"
                for log in logs_to_summarize
            ]
        )

        existing_summary_obj = (
            self.db.query(ConversationSummary)
            .filter(
                ConversationSummary.session_id == session_id
            )
            .first()
        )

        existing_summary = (
            existing_summary_obj.summary
            if existing_summary_obj
            else ""
        )

        new_summary = update_summary(
            existing_summary=existing_summary,
            messages_to_summarize=summary_text
        )

        if existing_summary_obj:
            existing_summary_obj.summary = new_summary

        else:
            self.db.add(
                ConversationSummary(
                    session_id=session_id,
                    summary=new_summary
                )
            )

        # delete summarized messages
        for log in logs_to_summarize:
            self.db.delete(log)

        self.db.commit()

    def close(self):
        self.db.close()