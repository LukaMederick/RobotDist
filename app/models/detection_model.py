from pydantic import BaseModel
from typing import Optional

class DetectionResponse(BaseModel):
    product: str
    confidence: float
    zone: str

class DetectionHistoryItem(BaseModel):
    id: int
    product: str
    confidence: float
    zone: str
    timestamp: str
