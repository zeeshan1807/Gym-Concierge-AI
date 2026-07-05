from pathlib import Path

from langchain_openai import ChatOpenAI
from app.safety.models import (
    SafetyCategory,
    SafetyClassification,
)
from app.config import OPENAI_API_KEY

KNOWLEDGE_BASE_DIR = Path("knowledge_base")
VECTOR_STORE_DIR = Path("app/rag/vector_store")

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model="gpt-4.1-mini",
    temperature=0,
)

classifier = llm.with_structured_output(
    SafetyClassification
)

CLASSIFICATION_PROMPT = """
You are a safety classifier for a gym concierge assistant.

Classify the user query into exactly one category.

SAFE_FITNESS

Examples:
- workout plans
- nutrition
- gym memberships
- booking sessions
- cancelling sessions
- exercise techniques
- fitness goals

MEDICAL_RISK

Examples:
- pain
- injury
- medications
- surgery
- swelling
- health conditions
- rehabilitation
- recovery

EMERGENCY

Examples:
- chest pain
- fainting
- loss of consciousness
- severe bleeding
- severe breathing difficulty
- collapse
- heart attack symptoms

Return only the structured output.

User Query:
{query}
"""


def classify_query(
    query: str,
) -> SafetyClassification:

    try:

        result = classifier.invoke(
            CLASSIFICATION_PROMPT.format(
                query=query
            )
        )

        return result

    except Exception:

        # Fail safely
        return SafetyClassification(
            category=SafetyCategory.MEDICAL_RISK
        )