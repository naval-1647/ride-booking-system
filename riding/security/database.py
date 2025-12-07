from motor.motor_asyncio import AsyncIOMotorClient
from bson.objectid import ObjectId

MONGO_URL = "mongodb://localhost:27017"
DB_NAME = "ride_security"

client = AsyncIOMotorClient(MONGO_URL)
db = client[DB_NAME]

# helper for ObjectId conversion
def to_object_id(id: str) -> ObjectId:
    return ObjectId(id)
