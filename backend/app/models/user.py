from pydantic import BaseModel, EmailStr, Field, constr

class FullName(BaseModel):
    firstname: constr(min_length=3)
    lastname: constr(min_length=3) = None

class UserBase(BaseModel):
    fullname: FullName
    email: EmailStr

class UserCreate(UserBase):
    password: constr(min_length=6)

class UserInDB(UserBase):
    id: str = Field(alias="_id")
    socketId: str | None = None
    password: str

class UserResponse(UserBase):
    id: str | None = Field(default=None, alias="_id")
    
    class Config:
        populate_by_name = True
