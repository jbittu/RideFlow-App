from fastapi import APIRouter, Depends, HTTPException, Query
from app.services.maps_service import maps_service
from app.routers.deps import get_current_user
from app.models.user import UserInDB

router = APIRouter(prefix="/maps", tags=["maps"])

@router.get("/get-coordinates")
async def get_coordinates(address: str = Query(..., min_length=3), current_user: UserInDB = Depends(get_current_user)):
    try:
        coordinates = await maps_service.get_address_coordinate(address)
        return coordinates
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/get-distance-time")
async def get_distance_time(
    origin: str = Query(..., min_length=3), 
    destination: str = Query(..., min_length=3),
    current_user: UserInDB = Depends(get_current_user)
):
    try:
        distance_time = await maps_service.get_distance_time(origin, destination)
        return distance_time
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/get-suggestions")
async def get_suggestions(input: str = Query(..., min_length=3), current_user: UserInDB = Depends(get_current_user)):
    try:
        suggestions = await maps_service.get_auto_complete_suggestions(input)
        return suggestions
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
