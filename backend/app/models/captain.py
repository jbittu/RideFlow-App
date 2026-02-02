from pydantic import BaseModel, EmailStr, Field, constr
from enum import Enum

class VehicleType(str, Enum):
    car = 'car'
    motorcycle = 'motorcycle'
    auto = 'auto'

class CaptainStatus(str, Enum):
    active = 'active'
    inactive = 'inactive'

class Vehicle(BaseModel):
    color: constr(min_length=3)
    plate: constr(min_length=3)
    capacity: int = Field(ge=1)
    vehicleType: VehicleType

class Location(BaseModel):
    ltd: float
    lng: float

class FullName(BaseModel):
    firstname: constr(min_length=3)
    lastname: constr(min_length=3) = None

class CaptainBase(BaseModel):
    fullname: FullName
    email: EmailStr
    vehicle: Vehicle

class CaptainCreate(CaptainBase):
    password: constr(min_length=6)

class CaptainInDB(CaptainBase):
    id: str = Field(alias="_id")
    socketId: str | None = None
    status: CaptainStatus = CaptainStatus.inactive
    location: Location | None = None
    password: str

class CaptainResponse(CaptainBase):
    id: str | None = Field(default=None, alias="_id")
    status: CaptainStatus
    location: Location | None = None

    class Config:
        populate_by_name = True
