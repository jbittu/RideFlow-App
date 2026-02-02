from fastapi import APIRouter, Depends, HTTPException, status
from app.models.captain import CaptainCreate, CaptainResponse, CaptainInDB
from app.services.captain_service import captain_service
from app.core.security import create_access_token, verify_password
from app.routers.deps import get_current_captain
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/captains", tags=["captains"])

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/register", response_model=dict, status_code=status.HTTP_201_CREATED)
async def register(captain: CaptainCreate):
    existing_captain = await captain_service.get_captain_by_email(captain.email)
    if existing_captain:
        raise HTTPException(status_code=400, detail="Captain already exists")
    
    new_captain = await captain_service.create_captain(captain)
    token = create_access_token(data={"_id": new_captain.id})
    return {"token": token, "captain": new_captain}

@router.post("/login", response_model=dict)
async def login(login_data: LoginRequest):
    captain = await captain_service.get_captain_by_email(login_data.email)
    if not captain or not verify_password(login_data.password, captain.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    token = create_access_token(data={"_id": captain.id})
    return {"token": token, "captain": captain}

@router.get("/profile", response_model=CaptainResponse)
async def get_profile(current_captain: CaptainInDB = Depends(get_current_captain)):
    return current_captain

@router.get("/logout")
async def logout(current_captain: CaptainInDB = Depends(get_current_captain)):
    return {"message": "Logged out successfully"}
