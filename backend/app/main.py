from fastapi import FastAPI

from app.api.routes.system import router as system_router
from app.api.routes.products import router as products_router
from app.api.routes.inventory import router as inventory_router

app = FastAPI(
    title="RetailPilot AI",
    description="Intelligent Retail Inventory Management System",
    version="1.0.0",
    debug=True
)

app.include_router(system_router)
app.include_router(products_router)
app.include_router(inventory_router)