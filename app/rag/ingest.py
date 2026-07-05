from pathlib import Path

from app.config import OPENAI_API_KEY
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

KNOWLEDGE_BASE_DIR = Path("knowledge_base")
VECTOR_STORE_DIR = Path("app/rag/vector_store")

def load_documents():
    documents = []
    pdf_files = KNOWLEDGE_BASE_DIR.glob("*.pdf")

    for pdf_file in pdf_files:
        print(f"Loading: {pdf_file}")

        loader = PyPDFLoader(str(pdf_file))
        docs = loader.load()

        documents.extend(docs)

    print(f"Loaded {len(documents)} pages")
    return documents


def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    return chunks


def build_vector_store(chunks):
    embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings,
    )

    return vector_store


def save_vector_store(vector_store):
    VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)

    vector_store.save_local(str(VECTOR_STORE_DIR))

    print(f"Vector store saved to {VECTOR_STORE_DIR}")


def main():
    documents = load_documents()

    chunks = chunk_documents(documents)

    vector_store = build_vector_store(chunks)

    save_vector_store(vector_store)

    print("Ingestion completed successfully.")


if __name__ == "__main__":
    main()