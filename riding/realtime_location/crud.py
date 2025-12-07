# riding/realtime_location/crud.py
from typing import Dict, List, Optional
from uuid import uuid4
from datetime import datetime
from .schemas import UpsertLocation, LocationPoint, LocationResponse, LocationHistoryResponse
from ..database import locations_collection

# In-memory stores
_latest: Dict[int, Dict] = {}
_history: Dict[int, List[Dict]] = {}
_ids: Dict[int, str] = {}

def _short_id() -> str:
    return uuid4().hex[:12]

async def upsert_position(data: UpsertLocation) -> LocationResponse:
    """
    Save or update the latest location of a user in MongoDB.
    """
    if data.user_id not in _ids:
        _ids[data.user_id] = _short_id()

    point = {
        "_id": _short_id(),  # unique ID for MongoDB
        "user_id": data.user_id,
        "role": data.role,
        "latitude": data.latitude,
        "longitude": data.longitude,
        "speed": data.speed if data.speed is not None else 0.0,
        "bearing": data.bearing if data.bearing is not None else 0.0,
        "accuracy": getattr(data, "accuracy", None),
        "timestamp": datetime.utcnow(),
    }

    # Save in-memory
    _latest[data.user_id] = point
    _history.setdefault(data.user_id, []).append(point)

    # Save in MongoDB
    await locations_collection.insert_one(point)

    # Map MongoDB _id to id for response
    response_data = point.copy()
    response_data["id"] = str(response_data.pop("_id"))

    return LocationResponse(**response_data)


async def get_latest(user_id: int) -> Optional[LocationResponse]:
    """
    Get the latest location of a user.
    """
    # First try in-memory
    point = _latest.get(user_id)

    # Fallback to MongoDB if not in memory
    if not point:
        point = await locations_collection.find_one(
            {"user_id": user_id}, sort=[("timestamp", -1)]
        )
        if not point:
            return None
        _latest[user_id] = point
        _history.setdefault(user_id, []).append(point)

    # Map _id to id for response
    response_data = point.copy()
    response_data["id"] = str(response_data.pop("_id"))

    return LocationResponse(**response_data)


async def get_history(user_id: int, limit: Optional[int] = None) -> List[LocationHistoryResponse]:
    # In-memory history
    history = _history.get(user_id)

    # Fallback to MongoDB
    if not history:
        cursor = locations_collection.find({"user_id": user_id}).sort("timestamp", 1)
        if limit:
            cursor = cursor.limit(limit)
        history = [doc async for doc in cursor]
        _history[user_id] = history

    # Transform to LocationHistoryResponse
    points_list = []
    for point in history:
        points_list.append(LocationPoint(
            user_id=point["user_id"],
            role=point["role"],
            latitude=point["latitude"],
            longitude=point["longitude"],
            speed=point.get("speed", 0.0),
            bearing=point.get("bearing", 0.0),
            accuracy=point.get("accuracy"),
            timestamp=point["timestamp"]
        ))

    return [LocationHistoryResponse(user_id=user_id, role=history[0]["role"], points=points_list)]
