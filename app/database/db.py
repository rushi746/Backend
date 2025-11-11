from motor.motor_asyncio import AsyncIOMotorClient

# Mongo URI with timeout (2 seconds)
MONGO_URI = "mongodb://localhost:27017/?serverSelectionTimeoutMS=2000"

# Initialize variables globally
client = None
db = None

try:
    # Attempt connection
    client = AsyncIOMotorClient(MONGO_URI)
    db = client["fastapi_crud_db"]
    # Try pinging MongoDB
    client.admin.command("ping")
    print("✅ MongoDB connected successfully - db.py:16")
except Exception as e:
    print("❌ MongoDB connection failed - db.py:18", e)

def get_database():
    """Return the active MongoDB database instance."""
    if db is None:
        raise ConnectionError("❌ Database not initialized. Check MongoDB connection.")
    return db
