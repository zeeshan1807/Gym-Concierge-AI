from pathlib import Path

from app.config import OPENAI_API_KEY
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

VECTOR_STORE_DIR = Path("app/rag/vector_store")


def load_vector_store() -> FAISS:
    """
    Load the persisted FAISS vector store from disk.
    """

    embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)

    vector_store = FAISS.load_local(
        folder_path=str(VECTOR_STORE_DIR),
        embeddings=embeddings,
        allow_dangerous_deserialization=True,
    )

    return vector_store


def get_retriever(k: int = 4):
    """
    Return a retriever instance.
    """

    vector_store = load_vector_store()

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k},
    )

    return retriever

if __name__ == "__main__":
    retriever = get_retriever()

    docs = retriever.invoke(
        "How many days per week should beginners train?"
    )

    for idx, doc in enumerate(docs, start=1):
        print(f"\nDocument {idx}")
        print(doc.page_content[:500])
        print("-" * 80)