from pydantic import BaseModel
from typing import Optional

class ModerationRequest(BaseModel):
    text: str

class ModerationResult(BaseModel):
    label: str
    category: Optional[str] = None
    confidence: float
    explanation: Optional[str] = None
