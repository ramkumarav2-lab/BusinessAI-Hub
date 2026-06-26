from fastapi import FastAPI

from app.config import settings
from app.api.v1.categories import router as category_router
from app.api.v1.brands import router as brand_router
from app.api.v1.suppliers import router as supplier_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


@app.get("/")
def root():

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }

app.include_router(auth_router, prefix="/api/v1")
app.include_router(category_router, prefix="/api/v1")
app.include_router(brand_router,prefix="/api/v1",)
app.include_router(supplier_router,prefix="/api/v1",)

