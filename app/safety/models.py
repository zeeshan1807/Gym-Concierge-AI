from enum import Enum

from pydantic import BaseModel


class SafetyCategory(str, Enum):
    SAFE_FITNESS = "SAFE_FITNESS"
    MEDICAL_RISK = "MEDICAL_RISK"
    EMERGENCY = "EMERGENCY"


class SafetyClassification(BaseModel):
    category: SafetyCategory