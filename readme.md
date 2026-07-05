# Gym Concierge AI

An AI-powered Gym Concierge Assistant that helps users answer fitness-related questions, book or cancel workout sessions, and escalate complex issues to a human trainer. The project demonstrates a production-oriented conversational AI architecture using Retrieval-Augmented Generation (RAG), tool calling, conversation memory, and a deterministic safety layer.

---

## Features

* AI-powered conversational assistant
* Retrieval-Augmented Generation (RAG) using a gym knowledge base
* Workout session booking and cancellation
* Human escalation workflow
* Conversation memory with:
  * Rolling summary of older conversations
  * Last 4 conversation turns retained in full
* Safety layer for medical and emergency queries
* Structured LLM outputs using Pydantic models
* SQLite persistence using SQLAlchemy
* FastAPI REST API

---

## Architecture

```text
                User Request
                      │
                      ▼
              Safety Classifier
                      │
        ┌─────────────┴─────────────┐
        │                           │
 SAFE_FITNESS                MEDICAL / EMERGENCY
        │                           │
        ▼                           ▼
 Conversation Memory         Safety Response
        │
        ▼
 LangChain OpenAI Agent
        │
        ▼
  ┌────────────────────────────────────────────┐
  │                Tools                       │
  │                                            │
  │ • search_knowledge_base                    │
  │ • book_workout_session                     │
  │ • cancel_workout_session                   │
  │ • escalate_to_human                        │
  └────────────────────────────────────────────┘
        │
        ▼
 Service Layer
        │
        ▼
 SQLite / FAISS
```

---

## Tech Stack

| Category      | Technologies      |
| ------------- | ----------------- |
| Language      | Python 3.11+      |
| API           | FastAPI           |
| LLM Framework | LangChain         |
| LLM           | OpenAI GPT Models |
| Embeddings    | OpenAI Embeddings |
| Vector Store  | FAISS             |
| Database      | SQLite            |
| ORM           | SQLAlchemy        |
| Validation    | Pydantic          |

---

## Project Structure

```text
app/
├── agents/
├── api/
│   └── routers/
├── db/
├── knowledge_base/
├── memory/
├── models/
├── rag/
├── safety/
├── schemas/
├── services/
├── tools/
├── config.py
└── main.py

```

---

## Setup

### Clone the repository

```bash
git clone <repository-url>
cd gym-concierge-ai
```

### Create a virtual environment

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## Build the Knowledge Base

Place your PDF(s) inside the `app/knowledge_base/` directory.

Generate the FAISS index:

```bash
python -m app.rag.ingest
```

---

## Initialize the Database

```bash
python -m app.db.init_db
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

API documentation:

```
http://localhost:8000/docs
```

---

## API Endpoints

### Health Check

```http
GET /health
```

Response

```json
{
  "status": "healthy"
}
```

---

### Chat

```http
POST /chat
```

Request

```json
{
  "session_id": "user-123",
  "message": "Book a strength training session tomorrow at 6 PM."
}
```

Response

```json
{
  "response": "Sure! What is your name so I can complete the booking?",
  "safety_category": "SAFE_FITNESS",
  "latency_ms": 1089
}
```

---

## Core Components

### Conversation Memory

* Stores complete recent conversation history
* Summarizes older interactions
* Preserves:
  * user goals
  * workout preferences
  * appointment details
  * unresolved issues
  * previous escalations

### Safety Layer

Queries are classified into:

* `SAFE_FITNESS`
* `MEDICAL_RISK`
* `EMERGENCY`

Medical and emergency queries bypass the agent and return deterministic safety responses.

### RAG

* PDF ingestion
* Recursive chunking
* OpenAI embeddings
* FAISS vector search
* Context-grounded responses
* Generic fallback guidance when appropriate

---

## Future Improvements

* PostgreSQL instead of SQLite
* Redis-backed conversation memory
* Authentication and user management
* Streaming responses
* Tool execution tracing and analytics
* Docker support
* CI/CD pipeline
* Unit and integration test suite
* Observability (LangSmith/OpenTelemetry)
* Background task processing for notifications
* Multi-document knowledge base management

---

## License

This project is intended as a personal learning and portfolio project. 