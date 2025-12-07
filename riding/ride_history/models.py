from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Ride(Base):
    __tablename__ = "rides"

    ride_id = Column(Integer, primary_key=True, index=True)
    rider_id = Column(Integer, index=True)
    driver_id = Column(Integer)
    pickup = Column(String)
    drop = Column(String)
    fare = Column(Float)
    status = Column(String)  # pending, completed, canceled
    date = Column(DateTime, default=datetime.utcnow)
