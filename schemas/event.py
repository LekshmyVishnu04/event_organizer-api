
from pydantic import BaseModel
from datetime import date


# Schema for creating an event
class EventCreate(BaseModel):

    title: str

    description: str | None = None

    event_date: date

    location: str

    attendees: int

    budget: float


# Schema for returning event details
class EventResponse(BaseModel):

    id: int

    title: str

    description: str | None = None

    event_date: date

    location: str

    attendees: int

    budget: float

    model_config = {"from_attributes": True}
