from fastapi import FastAPI

from .database import engine
from . import models

from .routers import auth
from .routers import documents

from .scheduler import start_scheduler


# ==========================
# Create Database Tables
# ==========================

models.Base.metadata.create_all(
    bind=engine
)


# ==========================
# FastAPI App
# ==========================

app = FastAPI(
    title="Document Management API",
    version="1.0.0"
)


# ==========================
# Include Routers
# ==========================

app.include_router(
    auth.router
)

app.include_router(
    documents.router
)


# ==========================
# Startup Event
# ==========================

@app.on_event("startup")
def startup_event():

    start_scheduler()



# ==========================
# Home Route
# ==========================

@app.get("/")
def home():

    return {
        "message": "Document Management API Running"
    }

@app.get("/")
def home():

    return {
        "message": "Document Management API Running"
    }


@app.get("/")
def home():

    return {
        "message": "Document Management API Running"
    }