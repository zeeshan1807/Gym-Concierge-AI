from fastapi import FastAPI

from app.api import api_router

app = FastAPI(
    title="Gym Concierge AI",
    version="1.0.0",
    description="AI-powered gym concierge assistant",
)

app.include_router(api_router)