from fastapi import FastAPI
from app.api.products import router as products_router
from app.database.config_sqlite import engine
from app.database.models import Base

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Product Management API",
    description="A CRUD API for managing products with SQLite (for testing)",
    version="1.0.0"
)

# Include routers
app.include_router(products_router)


@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Welcome to Product Management API",
        "docs": "/docs",
        "openapi": "/openapi.json"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

