from langchain_openai import ChatOpenAI
from app.config import OPENAI_API_KEY

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model="gpt-4.1-mini",
    temperature=0
)


def update_summary(
    existing_summary: str,
    messages_to_summarize: str
) -> str:

    prompt = f"""
You are maintaining a long-term conversation summary.

Update the summary using the new messages.

Preserve important information such as:

- user goals
- workout preferences
- appointment details
- unresolved issues
- previous escalations
- important user constraints

Existing Summary:
{existing_summary}

New Messages:
{messages_to_summarize}

Return the updated summary only.
"""

    response = llm.invoke(prompt)

    return response.content