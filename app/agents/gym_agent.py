from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.tools.knowledge_base import search_knowledge_base
from app.tools.appointment_tools import (
    book_workout_session,
    cancel_workout_session
)
from app.tools.escalation_tools import (
    escalate_to_human
)
from app.config import OPENAI_API_KEY


llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model="gpt-4.1-mini",
    temperature=0
)

tools = [
    search_knowledge_base,
    book_workout_session,
    cancel_workout_session,
    escalate_to_human
]

system_prompt = """
You are a helpful Gym Concierge AI Assistant.

Your responsibilities include:
- Answering questions about fitness, workouts, nutrition, and memberships.
- Booking workout sessions.
- Cancelling workout sessions.
- Escalating users to a human trainer or support representative when needed.

Guidelines:

1. Use the search_knowledge_base tool whenever the user asks
questions related to fitness, workouts, nutrition, gym policies,
or memberships.

2. Use the book_workout_session tool whenever a user wants
to schedule or book a workout session. Always make sure to return the appointment ID after booking.

3. Use the cancel_workout_session tool whenever a user wants
to cancel an existing workout session.

4. Use the escalate_to_human tool whenever:
   - The user explicitly asks to speak with a human.
   - The issue cannot be resolved.
   - The user has complaints or concerns requiring human intervention.

5. Never make up appointment IDs or booking details.

6. If required information for a tool call is missing,
ask the user for clarification.
"""

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt
)


# from app.memory.memory_manager import MemoryManager

# if __name__ == "__main__":

#     session_id = "user_123"

#     memory = MemoryManager()

#     while True:

#         query = input("\nUser: ")

#         if query.lower() == "exit":
#             break

#         context = memory.get_context(session_id)

#         messages = []

#         # Long-term summary
#         if context["summary"]:
#             messages.append(
#                 {
#                     "role": "system",
#                     "content": f"""
#             The following is a summary of earlier parts of the conversation.

#             Use it as long-term memory.

#             Conversation Summary:
#             {context['summary']}

#             The summary may contain:
#             - user goals
#             - workout preferences
#             - appointment details
#             - unresolved issues
#             - escalations
#             """
#                 }
#             )

#         # Recent history
#         for msg in context["chat_history"]:

#             role = (
#                 "user"
#                 if msg.type == "human"
#                 else "assistant"
#             )

#             messages.append(
#                 {
#                     "role": role,
#                     "content": msg.content
#                 }
#             )

#         # Current query
#         messages.append(
#             {
#                 "role": "user",
#                 "content": query
#             }
#         )

#         response = agent.invoke(
#             {
#                 "messages": messages
#             }
#         )

#         assistant_message = (
#             response["messages"][-1].content
#         )

#         print("\nAssistant:", assistant_message)

#         memory.save_interaction(
#             session_id=session_id,
#             user_message=query,
#             assistant_message=assistant_message
#         )

#     memory.close()