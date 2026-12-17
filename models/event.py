
from sqlalchemy import Column, Integer, String, Date, Float

from database.connection import Base


class Event(Base):

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(150), nullable=False)

    description = Column(String(500), nullable=True)

    event_date = Column(Date, nullable=False)

    location = Column(String(150), nullable=False)

    attendees = Column(Integer, nullable=False)

    budget = Column(Float, nullable=False)
