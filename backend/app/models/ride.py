from pydantic import BaseModel, Field, constr
from enum import Enum
from datetime import datetime

class RideStatus(str, Enum):
    pending = 'pending'
    accepted = 'accepted'
    ongoing = 'ongoing'
    completed = 'completed'
    cancelled = 'cancelled'

class RideBase(BaseModel):
    pickup: constr(min_length=3)
    destination: constr(min_length=3)
    fare: float
    vehicleType: str

class RideCreate(RideBase):
    pass

class RideInDB(RideBase):
    id: str = Field(alias="_id")
    user: str
    captain: str | None = None
    status: RideStatus = RideStatus.pending
    duration: float | None = None
    distance: float | None = None
    paymentID: str | None = None
    orderId: str | None = None
    signature: str | None = None
    otp: str
    
    class Config:
        populate_by_name = True

class RideResponse(RideInDB):
    pass
