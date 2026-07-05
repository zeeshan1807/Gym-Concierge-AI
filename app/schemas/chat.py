from typing import List, Optional
from pydantic import BaseModel


class ChatServiceResponse(BaseModel):
    response: str
    safety_category: str
    latency_ms: int