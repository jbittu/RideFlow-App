from fastapi import APIRouter, Depends, HTTPException, Query, Body
from app.services.ride_service import ride_service
from app.services.maps_service import maps_service
from app.routers.deps import get_current_user, get_current_captain
from app.models.user import UserInDB
from app.models.captain import CaptainInDB
from app.models.ride import RideCreate, RideResponse
from app.socket_events import sio

router = APIRouter(prefix="/rides", tags=["rides"])

@router.post("/create", status_code=201)
async def create_ride(ride: RideCreate, current_user: UserInDB = Depends(get_current_user)):
    try:
        new_ride = await ride_service.create_ride(ride, current_user.id)
        
        # Get coordinates for pickup
        pickup_coordinates = await maps_service.get_address_coordinate(ride.pickup)
        
        # Get captains in radius
        captains = await maps_service.get_captains_in_the_radius(pickup_coordinates['ltd'], pickup_coordinates['lng'], 2)
        
        # Prepare ride data for socket
        ride_data = new_ride.model_dump(by_alias=True)
        ride_data['user'] = current_user.model_dump(by_alias=True) # Embed user details
        ride_data['otp'] = "" # limit info
        
        # Emit to captains
        for captain in captains:
            if 'socketId' in captain and captain['socketId']:
                await sio.emit('new-ride', ride_data, to=captain['socketId'])
                
        return new_ride
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/get-fare")
async def get_fare(pickup: str, destination: str, current_user: UserInDB = Depends(get_current_user)):
    try:
        fare = await ride_service.get_fare(pickup, destination)
        return fare
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/confirm")
async def confirm_ride(rideId: str = Body(..., embed=True), current_captain: CaptainInDB = Depends(get_current_captain)):
    try:
        ride = await ride_service.confirm_ride(rideId, current_captain.id)
        
        ride_data = ride.model_dump(by_alias=True)
        # Note: ride service already embedded user
        
        if ride_data['user'].get('socketId'):
             await sio.emit('ride-confirmed', ride_data, to=ride_data['user']['socketId'])
             
        return ride
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/start-ride")
async def start_ride(rideId: str, otp: str, current_captain: CaptainInDB = Depends(get_current_captain)):
    try:
        ride = await ride_service.start_ride(rideId, otp, current_captain.id)
        
        ride_data = ride.model_dump(by_alias=True)
        if ride_data['user'].get('socketId'):
             await sio.emit('ride-started', ride_data, to=ride_data['user']['socketId'])

        return ride
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/end-ride")
async def end_ride(rideId: str = Body(..., embed=True), current_captain: CaptainInDB = Depends(get_current_captain)):
    try:
        ride = await ride_service.end_ride(rideId, current_captain.id)
        
        ride_data = ride.model_dump(by_alias=True)
        if ride_data['user'].get('socketId'):
             await sio.emit('ride-ended', ride_data, to=ride_data['user']['socketId'])

        return ride
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
