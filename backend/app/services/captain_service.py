from app.models.captain import CaptainCreate, CaptainInDB
from app.core.db import get_database
from app.core.security import get_password_hash
from bson.objectid import ObjectId

class CaptainService:
    async def create_captain(self, captain: CaptainCreate) -> CaptainInDB:
        db = await get_database()
        captain_dict = captain.model_dump()
        captain_dict['password'] = get_password_hash(captain_dict['password'])
        captain_dict['status'] = 'inactive'
        
        result = await db.captains.insert_one(captain_dict)
        captain_dict['_id'] = str(result.inserted_id)
        return CaptainInDB(**captain_dict)

    async def get_captain_by_email(self, email: str) -> CaptainInDB | None:
        db = await get_database()
        captain = await db.captains.find_one({"email": email})
        if captain:
            captain['_id'] = str(captain['_id'])
            return CaptainInDB(**captain)
        return None
        
    async def get_captain_by_id(self, captain_id: str) -> CaptainInDB | None:
        db = await get_database()
        try:
            captain = await db.captains.find_one({"_id": ObjectId(captain_id)})
            if captain:
                captain['_id'] = str(captain['_id'])
                return CaptainInDB(**captain)
        except:
            return None
        return None

captain_service = CaptainService()
