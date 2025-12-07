from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    ride_id = Column(Integer, nullable=False)  # associate with ride
    reviewer_id = Column(Integer, nullable=False)  # who gave the review
    reviewee_id = Column(Integer, nullable=False)  # who receives the review
    rating = Column(Float, nullable=False)
    feedback = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
