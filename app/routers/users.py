from fastapi import APIRouter, HTTPException
from app.schemas.user_schema import User
from app.models import user_model

router = APIRouter(prefix="/user", tags=["Users"])


# 🟢 Get all users
@router.get("/")
async def list_users():
    users = await user_model.get_all_users()

    # Convert ObjectId to string
    for user in users:
        user["_id"] = str(user["_id"])

    return users


# 🟡 Create new user
@router.post("/")
async def create_user(user: User):
    user_dict = user.dict(by_alias=True)
    user_dict.pop("_id", None)  # ✅ remove _id if present
    user_id = await user_model.create_user(user_dict)
    return {"message": "User created successfully", "id": user_id}


# 🔵 Get single user by ID
@router.get("/{user_id}")
async def get_user(user_id: str):
    user = await user_model.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Convert ObjectId to string for response
    user["_id"] = str(user["_id"])

    return user
