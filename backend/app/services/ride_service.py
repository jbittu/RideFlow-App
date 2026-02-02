from app.models.ride import RideCreate, RideInDB
from app.core.db import get_database
from app.services.maps_service import maps_service
from bson.objectid import ObjectId
from datetime import datetime
import random
import string

class RideService:
    def generate_otp(self, length=6):
        return ''.join(random.choices(string.digits, k=length))

    async def create_ride(self, ride: RideCreate, user_id: str) -> RideInDB:
        ride_dict = ride.model_dump()
        ride_dict['user'] = user_id
        ride_dict['otp'] = self.generate_otp()
        
        db = await get_database()
        result = await db.rides.insert_one(ride_dict)
        ride_dict['_id'] = str(result.inserted_id)
        return RideInDB(**ride_dict)

    async def get_fare(self, pickup: str, destination: str):
        if not pickup or not destination:
             raise Exception('Pickup and Destination are required')
             
        distance_time = await maps_service.get_distance_time(pickup, destination)
        
        # distance in meters, duration in seconds
        distance_km = distance_time['distance']['value'] / 1000
        duration_min = distance_time['duration']['value'] / 60
        
        base_fare = {
            'auto': 30,
            'car': 50,
            'moto': 20
        }
        
        per_km_rate = {
            'auto': 10,
            'car': 15,
            'moto': 8
        }
        
        per_min_rate = {
            'auto': 2,
            'car': 3,
            'moto': 1.5
        }
        
        fare = {
            'auto': round(base_fare['auto'] + (distance_km * per_km_rate['auto']) + (duration_min * per_min_rate['auto']), 2),
            'car': round(base_fare['car'] + (distance_km * per_km_rate['car']) + (duration_min * per_min_rate['car']), 2),
            'moto': round(base_fare['moto'] + (distance_km * per_km_rate['moto']) + (duration_min * per_min_rate['moto']), 2)
        }
        
        return fare

    async def confirm_ride(self, ride_id: str, captain_id: str) -> RideInDB:
        db = await get_database()
        
        await db.rides.find_one_and_update(
            {"_id": ObjectId(ride_id)},
            {"$set": {
                "status": "accepted",
                "captain": captain_id
            }}
        )
        
        ride = await db.rides.find_one({"_id": ObjectId(ride_id)})
        # Populate user not directly possible in one query with Motor easily, fetch separate or aggregate
        # For now return ride, caller handles populate if needed or we fetch user here
        user = await db.users.find_one({"_id": ObjectId(ride['user'])})
        ride['user'] = user # simple embed for return
        ride['user']['_id'] = str(ride['user']['_id'])
        ride['_id'] = str(ride['_id'])
        
        return RideInDB(**ride)

    async def start_ride(self, ride_id: str, otp: str, captain_id: str) -> RideInDB:
        db = await get_database()
        
        ride = await db.rides.find_one({"_id": ObjectId(ride_id)})
        if not ride:
            raise Exception("Ride not found")
            
        if ride['status'] != 'accepted':
            raise Exception("Ride not accepted")
            
        if ride['otp'] != otp:
             raise Exception("Invalid OTP")
             
        await db.rides.find_one_and_update(
            {"_id": ObjectId(ride_id)},
            {"$set": {
                "status": "ongoing"
            }}
        )
        
        ride = await db.rides.find_one({"_id": ObjectId(ride_id)})
        user = await db.users.find_one({"_id": ObjectId(ride['user'])})
        ride['user'] = user
        ride['user']['_id'] = str(ride['user']['_id'])
        ride['_id'] = str(ride['_id'])
        
        return RideInDB(**ride)

    async def end_ride(self, ride_id: str, captain_id: str) -> RideInDB:
        db = await get_database()
        
        await db.rides.find_one_and_update(
            {"_id": ObjectId(ride_id)},
            {"$set": {
                "status": "completed"
            }}
        )
        
        ride = await db.rides.find_one({"_id": ObjectId(ride_id)})
        user = await db.users.find_one({"_id": ObjectId(ride['user'])})
        ride['user'] = user
        ride['user']['_id'] = str(ride['user']['_id'])
        ride['_id'] = str(ride['_id'])
        
        return RideInDB(**ride)

ride_service = RideService()
