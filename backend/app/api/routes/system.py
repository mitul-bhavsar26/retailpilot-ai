
from fastapi import APIRouter


router = APIRouter(tags=["System"])


@router.get("/")
def home():
    return {
        "message": "Welcome to RetailPilot AI!",
        "status": "Running"
    }


@router.get("/health")
def health_check():
    return {
        "status": "Healthy"
    }
