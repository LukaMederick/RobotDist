from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.detection import router as detection_router
import os

app = FastAPI(
    title="Robot Logistico IA API",
    description="API para detección de objetos logísticos con YOLOv8"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(detection_router)

# Ensure uploads directory exists
os.makedirs("uploads", exist_ok=True)

@app.get("/")
def read_root():
    return {"message": "Robot Logistico IA API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
