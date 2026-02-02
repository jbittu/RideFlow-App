import httpx
from app.core.config import settings
from app.core.db import get_database

class MapsService:
    async def get_address_coordinate(self, address: str):
        api_key = settings.GOOGLE_MAPS_API
        url = f"https://maps.googleapis.com/maps/api/geocode/json?address={address}&key={api_key}"
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            data = response.json()
            
            if data['status'] == 'OK':
                location = data['results'][0]['geometry']['location']
                return {
                    "ltd": location['lat'],
                    "lng": location['lng']
                }
            else:
                raise Exception("Unable to fetch coordinates")

    async def get_distance_time(self, origin: str, destination: str):
        if not origin or not destination:
            raise Exception("Origin and destination are required")
            
        api_key = settings.GOOGLE_MAPS_API
        url = f"https://maps.googleapis.com/maps/api/distancematrix/json?origins={origin}&destinations={destination}&key={api_key}"
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            data = response.json()
            
            if data['status'] == 'OK':
                if data['rows'][0]['elements'][0]['status'] == 'ZERO_RESULTS':
                    raise Exception("No routes found")
                
                return data['rows'][0]['elements'][0]
            else:
                raise Exception("Unable to fetch distance and time")

    async def get_auto_complete_suggestions(self, input: str):
        if not input:
            raise Exception("Query is required")
            
        api_key = settings.GOOGLE_MAPS_API
        url = f"https://maps.googleapis.com/maps/api/place/autocomplete/json?input={input}&key={api_key}"
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            data = response.json()
            
            if data['status'] == 'OK':
                return [prediction['description'] for prediction in data['predictions']]
            else:
                raise Exception("Unable to fetch suggestions")

    async def get_captains_in_the_radius(self, ltd: float, lng: float, radius: float):
        # radius in km
        db = await get_database()
        
        # MongoDB $geoWithin with $centerSphere requires radius in radians
        # Earth radius approx 6371 km
        radius_in_radians = radius / 6371
        
        captains = await db.captains.find({
            "location": {
                "$geoWithin": {
                    "$centerSphere": [[ltd, lng], radius_in_radians]
                }
            }
        }).to_list(length=100)
        
        return captains

maps_service = MapsService()
