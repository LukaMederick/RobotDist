from fastapi import APIRouter, UploadFile, File
from app.models.detection_model import DetectionResponse, DetectionHistoryItem
from app.services.detector_service import detector_service
from typing import List

router = APIRouter()

@router.post("/detect", response_model=DetectionResponse)
async def detect_object(file: UploadFile = File(...)):
    contents = await file.read()
    result = detector_service.process_image(contents)
    if result:
        return DetectionResponse(**result)
    return DetectionResponse(product="Error", confidence=0.0, zone="Error")

@router.get("/history", response_model=List[DetectionHistoryItem])
async def get_history():
    return detector_service.get_history()
