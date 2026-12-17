
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.connection import get_db

from schemas.event import EventCreate, EventResponse

from services.event import (
    create_event,
    get_all_events,
    get_event_by_id,
    update_event,
    delete_event
)


# Create router
router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


# 1. POST - Create Event
@router.post("/", response_model=EventResponse)
def add_event(
    event: EventCreate,
    db: Session = Depends(get_db)
):

    return create_event(db, event)


# 2. GET - Get All Events
@router.get("/", response_model=list[EventResponse])
def get_events(
    db: Session = Depends(get_db)
):

    return get_all_events(db)


# 3. GET - Get Event By ID
@router.get("/{event_id}", response_model=EventResponse)
def get_event(
    event_id: int,
    db: Session = Depends(get_db)
):

    event = get_event_by_id(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return event


# 4. PUT - Update Event
@router.put("/{event_id}", response_model=EventResponse)
def edit_event(
    event_id: int,
    event_data: EventCreate,
    db: Session = Depends(get_db)
):

    updated_event = update_event(db, event_id, event_data)

    if updated_event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return updated_event


# 5. DELETE - Delete Event
@router.delete("/{event_id}")
def remove_event(
    event_id: int,
    db: Session = Depends(get_db)
):

    deleted_event = delete_event(db, event_id)

    if deleted_event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return {
        "message": "Event deleted successfully"
    }
