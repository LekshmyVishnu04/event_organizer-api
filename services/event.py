
from sqlalchemy.orm import Session

from models.event import Event
from schemas.event import EventCreate


# 1. CREATE EVENT
def create_event(db: Session, event_data: EventCreate):

    new_event = Event(
        title=event_data.title,
        description=event_data.description,
        event_date=event_data.event_date,
        location=event_data.location,
        attendees=event_data.attendees,
        budget=event_data.budget
    )

    db.add(new_event)

    db.commit()

    db.refresh(new_event)

    return new_event


# 2. GET ALL EVENTS
def get_all_events(db: Session):

    events = db.query(Event).all()

    return events


# 3. GET EVENT BY ID
def get_event_by_id(db: Session, event_id: int):

    event = db.query(Event).filter(Event.id == event_id).first()

    return event


# 4. UPDATE EVENT
def update_event(db: Session, event_id: int, event_data: EventCreate):

    event = get_event_by_id(db, event_id)

    if event is None:
        return None

    event.title = event_data.title
    event.description = event_data.description
    event.event_date = event_data.event_date
    event.location = event_data.location
    event.attendees = event_data.attendees
    event.budget = event_data.budget

    db.commit()

    db.refresh(event)

    return event


# 5. DELETE EVENT
def delete_event(db: Session, event_id: int):

    event = get_event_by_id(db, event_id)

    if event is None:
        return None

    db.delete(event)

    db.commit()

    return event
