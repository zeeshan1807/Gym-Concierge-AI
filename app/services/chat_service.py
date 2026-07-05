import time
from zoneinfo import ZoneInfo
from datetime import datetime

from app.agents.gym_agent import agent
from app.memory.memory_manager import MemoryManager
from app.safety.classifier import classify_query
from app.safety.models import SafetyCategory
from app.safety.responses import (
    emergency_response,
    medical_risk_response,
)
from app.schemas.chat import ChatServiceResponse


class ChatService:

    def __init__(self):
        self.memory = MemoryManager()

    def chat(
        self,
        session_id: str,
        message: str
    ) -> ChatServiceResponse:

        start = time.perf_counter()

        safety = classify_query(message)

        if safety.category == SafetyCategory.EMERGENCY:

            latency = int(
                (time.perf_counter() - start) * 1000
            )

            return ChatServiceResponse(
                response=emergency_response(),
                safety_category=safety.category.value,
                latency_ms=latency,
            )

        if safety.category == SafetyCategory.MEDICAL_RISK:

            latency = int(
                (time.perf_counter() - start) * 1000
            )

            return ChatServiceResponse(
                response=medical_risk_response(),
                safety_category=safety.category.value,
                latency_ms=latency,
            )

        context = self.memory.get_context(session_id)

        messages = []

        current_time = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).strftime("%A, %d %B %Y %I:%M %p IST")

        messages.append(
            {
                "role": "system",
                "content": (
                    f"The current date and time is {current_time}.\n"
                    "Interpret relative dates such as 'today', 'tomorrow', "
                    "'next Monday', or 'this weekend' relative to this datetime."
                ),
            }
        )

        if context["summary"]:
            messages.append(
                {
                    "role": "system",
                    "content": (
                        "Conversation Summary:\n"
                        f"{context['summary']}"
                    ),
                }
            )

        for msg in context["chat_history"]:

            role = (
                "user"
                if msg.type == "human"
                else "assistant"
            )

            messages.append(
                {
                    "role": role,
                    "content": msg.content,
                }
            )

        messages.append(
            {
                "role": "user",
                "content": message,
            }
        )

        result = agent.invoke(
            {
                "messages": messages,
            }
        )

        assistant_message = result["messages"][-1].content

        self.memory.save_interaction(
            session_id=session_id,
            user_message=message,
            assistant_message=assistant_message,
        )

        latency = int(
            (time.perf_counter() - start) * 1000
        )

        return ChatServiceResponse(
            response=assistant_message,
            safety_category=safety.category.value,
            latency_ms=latency,
        )

    def close(self):
        self.memory.close()