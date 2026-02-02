from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from app.core.config import settings
from app.services.user_service import user_service
from app.services.captain_service import captain_service
from app.models.user import UserInDB
from app.models.captain import CaptainInDB

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login") # Just a placeholder

async def get_current_user(token: str = Depends(oauth2_scheme)) -> UserInDB:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
        user_id: str = payload.get("_id")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = await user_service.get_user_by_id(user_id)
    if user is None:
        raise credentials_exception
    return user

async def get_current_captain(token: str = Depends(oauth2_scheme)) -> CaptainInDB:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
        captain_id: str = payload.get("_id") # Assuming token payload is same
        if captain_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    captain = await captain_service.get_captain_by_id(captain_id)
    if captain is None:
        raise credentials_exception
    return captain
