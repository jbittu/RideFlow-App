import socketio
from app.core.db import get_database
from bson.objectid import ObjectId

sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins=[])
socket_app = socketio.ASGIApp(sio)

@sio.event
async def connect(sid, environ):
    print(f"Client connected: {sid}")

@sio.event
async def disconnect(sid):
    print(f"Client disconnected: {sid}")

@sio.on('join')
async def handle_join(sid, data):
    user_id = data.get('userId')
    user_type = data.get('userType')
    
    if not user_id or not user_type:
        return

    db = await get_database()
    
    if user_type == 'user':
        await db.users.find_one_and_update(
            {"_id": ObjectId(user_id)},
            {"$set": {"socketId": sid}}
        )
    elif user_type == 'captain':
        await db.captains.find_one_and_update(
            {"_id": ObjectId(user_id)},
            {"$set": {"socketId": sid}}
        )

@sio.on('update-location-captain')
async def handle_update_location(sid, data):
    user_id = data.get('userId')
    location = data.get('location') # expects {ltd, lng}
    
    if not user_id or not location or 'ltd' not in location or 'lng' not in location:
        return

    db = await get_database()
    
    await db.captains.find_one_and_update(
        {"_id": ObjectId(user_id)},
        {"$set": {
            "location": {
                "ltd": location['ltd'],
                "lng": location['lng']
            }
        }}
    )
