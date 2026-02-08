from contextlib import asynccontextmanager
from datetime import datetime
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel

from .api.routes import tasks, auth
from .api.auth_middleware import auth_middleware
from .utils.logging_config import setup_logging
from .config.database import async_engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    print("Starting up...")

    # Initialize logging
    setup_logging()

    # Create database tables
    async with async_engine.begin() as conn:
        # Create all tables defined in SQLModel models
        await conn.run_sync(SQLModel.metadata.create_all)

    yield  # This is where the application runs

    # Shutdown logic
    print("Shutting down...")
    # Perform any cleanup tasks here


# Create the FastAPI app with lifespan
app = FastAPI(
    title="Todo API",
    description="API for managing tasks in the Todo application",
    version="1.0.0",
    lifespan=lifespan
)


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Add the authentication middleware
app.middleware("http")(auth_middleware)


# Include the task routes
app.include_router(tasks.router, prefix="/api", tags=["tasks"])

# Include the auth routes
app.include_router(auth.router)


@app.get("/health")
async def health_check():
    """Health check endpoint to verify the API is running."""
    return {"status": "healthy", "service": "Todo API", "timestamp": datetime.utcnow().isoformat()}


@app.get("/")
async def root():
    """Root endpoint with basic information about the API."""
    return {
        "message": "Welcome to the Todo API",
        "version": "1.0.0",
        "documentation": "/docs"
    }


# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Resource not found"
    )


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Internal server error"
    )