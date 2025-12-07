# riding/realtime_location/routes.py
from fastapi import APIRouter, HTTPException, Query
from . import crud, schemas
from typing import List

router = APIRouter(prefix="/location", tags=["Real-Time Location"])

# --------- CRUD HTTP endpoints ---------

@router.post("/position", response_model=schemas.LocationResponse)
async def upsert_position(payload: schemas.UpsertLocation):
    """
    Save or update a user's current location and store it in MongoDB.
    """
    # Save to MongoDB (and in-memory if needed)
    res = await crud.upsert_position(payload)
    return res

@router.get("/position/{user_id}", response_model=schemas.LocationResponse)
async def get_latest_position(user_id: int):
    """
    Retrieve the latest location for a user from MongoDB.
    """
    res = await crud.get_latest(user_id)
    if not res:
        raise HTTPException(status_code=404, detail="No position yet for this user")
    return res


@router.get("/history/{user_id}", response_model=List[schemas.LocationHistoryResponse])
async def get_history(user_id: int, limit: int = Query(100, ge=1, le=5000)):
    """
    Retrieve a user's location history from MongoDB, limited to the last `limit` points.
    """
    res_list = await crud.get_history(user_id, limit)
    if not res_list:
        raise HTTPException(status_code=404, detail="No history for this user")
    return res_list  # Return the list of LocationHistoryResponse


@router.delete("/history/{user_id}")
async def clear_history(user_id: int):
    """
    Clear all stored locations for a user from MongoDB.
    """
    ok = await crud.clear_history(user_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Nothing to clear")
    return {"message": "History cleared"}
