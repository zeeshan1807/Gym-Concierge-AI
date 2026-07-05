from langchain.tools import tool
from langchain_openai import ChatOpenAI

from app.rag.retriever import get_retriever
from app.config import OPENAI_API_KEY

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model="gpt-4.1-mini",
    temperature=0
)


@tool
def search_knowledge_base(query: str) -> str:
    """
    Search the gym knowledge base for information about
    workouts, exercises, fitness guidelines, memberships,
    and nutrition advice.
    """

    retriever = get_retriever()

    docs = retriever.invoke(query)

    if not docs:
        return (
            "I couldn't find any relevant information in the "
            "knowledge base."
        )

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are a Gym Concierge AI Assistant.

If the provided context contains sufficient information:

- answer ONLY from context
- clearly state gym-specific information

If context is insufficient:

- provide only high-level generic fitness advice
- explicitly state that this is general guidance
- encourage consulting a trainer
- do NOT invent gym policies, pricing, trainer schedules, or memberships
- do NOT provide medical advice

Question:
{query}

Context:
{context}

Answer:
"""

    response = llm.invoke(prompt)

    sources = []

    for doc in docs:
        source = doc.metadata.get("source")
        page_number = doc.metadata.get("page")

        if source and source not in sources:
            source_text = source + f"Page : {page_number}"
            sources.append(source_text)

    answer = response.content

    if sources:
        answer += "\n\nSources:\n"
        answer += "\n".join(
            [f"- {source}" for source in sources]
        )

    return answer


# if __name__ == "__main__":
#     response = search_knowledge_base.invoke(
#         {
#             "query": "How many rest days should beginners take?"
#         }
#     )

#     print(response)