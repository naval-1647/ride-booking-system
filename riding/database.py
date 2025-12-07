# riding/database.py
from motor.motor_asyncio import AsyncIOMotorClient
from typing import Dict, List, Optional, Union

MONGO_DETAILS = "mongodb://localhost:27017"  # change if needed

# --- MongoDB Client and Database ---
client = AsyncIOMotorClient(MONGO_DETAILS)
database = client["ride_booking"]

# --- Collections ---
users_collection = database["users"]
drivers_collection = database["drivers"]
kyc_collection = database["kyc"]
payments_collection = database["payments"]
rides_collection = database["rides"]
reviews_collection = database["reviews"]
complaints_collection = database["complaints"]
locations_collection = database["locations"]  # new collection for realtime locations

# --- Helper Functions ---

def fix_id(document: Optional[Dict]) -> Optional[Dict]:
    """Convert MongoDB _id to string id in a single document."""
    if document:
        document["id"] = str(document["_id"])
        del document["_id"]
    return document

def fix_ids(documents: Optional[List[Dict]]) -> List[Dict]:
    """Convert MongoDB _id to string id for a list of documents."""
    if not documents:
        return []
    return [fix_id(doc) for doc in documents]

# Example usage:
# single_doc = await users_collection.find_one({"_id": some_id})
# single_doc = fix_id(single_doc)
# many_docs = await users_collection.find({}).to_list(100)
# many_docs = fix_ids(many_docs)
