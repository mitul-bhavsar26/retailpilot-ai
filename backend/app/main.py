from fastapi import FastAPI

from app.api.routes.system import router as system_router

app = FastAPI(
    title="RetailPilot AI",
    description="Intelligent Retail Inventory Management System",
    version="1.0.0"
)

app.include_router(system_router)