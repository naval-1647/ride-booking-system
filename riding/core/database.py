from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ride_booking"]

# Sequential IDs for riders
def get_next_rider_id():
    counter = db["counters"].find_one_and_update(
        {"_id": "rider_id"},
        {"$inc": {"seq": 1}},
        upsert=True,
        return_document=True
    )
    return counter["seq"]

# Sequential IDs for drivers
def get_next_driver_id():
    counter = db["counters"].find_one_and_update(
        {"_id": "driver_id"},
        {"$inc": {"seq": 1}},
        upsert=True,
        return_document=True
    )
    return counter["seq"]

# Sequential IDs for rides
def get_next_ride_id():
    counter = db["counters"].find_one_and_update(
        {"_id": "ride_id"},
        {"$inc": {"seq": 1}},
        upsert=True,
        return_document=True
    )
    return counter["seq"]


# ----------------------
# Real-time location functions
# ----------------------

def update_location(user_id: int, lat: float, lon: float, user_type: str):
    """
    Update the user's current location in MongoDB.
    user_type: "rider" or "driver"
    """
    collection_name = "riders" if user_type == "rider" else "drivers"
    db[collection_name].update_one(
        {"id": user_id},
        {"$set": {"location": {"lat": lat, "lon": lon}}},
        upsert=True  # creates record if user doesn't exist
    )

def get_location(user_id: int, user_type: str):
    """
    Get the current location of the user.
    Returns: {"lat": float, "lon": float} or None
    """
    collection_name = "riders" if user_type == "rider" else "drivers"
    user = db[collection_name].find_one({"id": user_id})
    if user and "location" in user:
        return user["location"]
    return None
