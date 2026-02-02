from fastapi import APIRouter, Depends, HTTPException, status
from app.models.user import UserCreate, UserResponse, UserInDB
from app.services.user_service import user_service
from app.core.security import create_access_token, verify_password
from app.routers.deps import get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/users", tags=["users"])

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/register", response_model=dict, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate):
    existing_user = await user_service.get_user_by_email(user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    
    new_user = await user_service.create_user(user)
    token = create_access_token(data={"_id": new_user.id})
    return {"token": token, "user": new_user}

@router.post("/login", response_model=dict)
async def login(login_data: LoginRequest):
    user = await user_service.get_user_by_email(login_data.email)
    if not user or not verify_password(login_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    token = create_access_token(data={"_id": user.id})
    return {"token": token, "user": user}

@router.get("/profile", response_model=UserResponse)
async def get_profile(current_user: UserInDB = Depends(get_current_user)):
    return current_user

@router.get("/logout")
async def logout(current_user: UserInDB = Depends(get_current_user)):
    # In a stateless JWT, logout is usually client-side (delete token).
    # Server-side blacklisting can be implemented if strict logout is needed.
    return {"message": "Logged out successfully"}
