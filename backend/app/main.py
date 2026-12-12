# Import libraries
from fastapi import FastAPI

# Import routers
from app.routers import applications

# Instantiate FastAPI application
app = FastAPI(
    title="Job Application Tracker API",
    description="REST API for managing job applications",
    version="0.1.0"
)

# Include routers
app.include_router(applications.router)

# Define API endpoints
@app.get("/")
def root():
    return {"message": "Job Application Tracker API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/version")
def get_version():
    return {"version": "0.1.0"}
