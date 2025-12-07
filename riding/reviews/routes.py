from fastapi import APIRouter, HTTPException
from bson import ObjectId
from . import crud, schemas

router = APIRouter(prefix="/reviews", tags=["Reviews"])

# --- Create a new review ---
@router.post("/", response_model=schemas.ReviewOut)
async def create_review_endpoint(review: schemas.ReviewCreate):
    return await crud.create_review(review)


# --- Get review by ID ---
@router.get("/{review_id}", response_model=schemas.ReviewOut)
async def read_review(review_id: str):
    # Validate ObjectId
    if not ObjectId.is_valid(review_id):
        raise HTTPException(status_code=400, detail="Invalid review ID format")

    review = await crud.get_review(review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


# --- Get all reviews for a specific user (reviewee) ---
@router.get("/user/{reviewee_id}", response_model=list[schemas.ReviewOut])
async def read_reviews_by_user(reviewee_id: str):
    # Optionally validate ObjectId if user IDs are ObjectId
    # if not ObjectId.is_valid(reviewee_id):
    #     raise HTTPException(status_code=400, detail="Invalid user ID")
    return await crud.get_reviews_by_user(reviewee_id)


# --- Update a review ---
@router.put("/{review_id}", response_model=schemas.ReviewOut)
async def update_review_endpoint(review_id: str, review: schemas.ReviewUpdate):
    # Validate ObjectId
    if not ObjectId.is_valid(review_id):
        raise HTTPException(status_code=400, detail="Invalid review ID format")

    updated = await crud.update_review(review_id, review)
    if not updated:
        raise HTTPException(status_code=404, detail="Review not found")
    return updated
