from app.database.db import get_database
from bson import ObjectId

db = get_database()  

async def get_all_users():  # ✅ plural "users"
    users = await db["users"].find().to_list(100)
    return users


async def create_user(user_data):
    new_user= await db["users"].insert_one(user_data)
    return str(new_user.inserted_id)

async def get_user_by_id(user_id):
    user= await db["users"].find_one({"_id":ObjectId(user_id)})
    return user