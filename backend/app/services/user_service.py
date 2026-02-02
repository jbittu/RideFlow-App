from app.models.user import UserCreate, UserInDB
from app.core.db import get_database
from app.core.security import get_password_hash
from bson.objectid import ObjectId

class UserService:
    async def create_user(self, user: UserCreate) -> UserInDB:
        db = await get_database()
        user_dict = user.model_dump()
        user_dict['password'] = get_password_hash(user_dict['password'])
        
        result = await db.users.insert_one(user_dict)
        user_dict['_id'] = str(result.inserted_id)
        return UserInDB(**user_dict)

    async def get_user_by_email(self, email: str) -> UserInDB | None:
        db = await get_database()
        user = await db.users.find_one({"email": email})
        if user:
            user['_id'] = str(user['_id'])
            return UserInDB(**user)
        return None

    async def get_user_by_id(self, user_id: str) -> UserInDB | None:
        db = await get_database()
        try:
            user = await db.users.find_one({"_id": ObjectId(user_id)})
            if user:
                user['_id'] = str(user['_id'])
                return UserInDB(**user)
        except:
            return None
        return None

user_service = UserService()
