
from fastapi import FastAPI

from database.connection import Base, engine

# Import Event model
from models.event import Event

# Import event router
from routers import event


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="Event Management API",
    description="API for managing events",
    version="1.0"
)


# Connect router
app.include_router(event.router)


# Home API
@app.get("/")
def home():

    return {
        "message": "Welcome to Event Management API"
    }
