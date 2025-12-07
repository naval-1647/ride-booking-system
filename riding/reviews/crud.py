from riding.database import reviews_collection
from bson.objectid import ObjectId
from .schemas import ReviewCreate, ReviewUpdate
from bson import ObjectId

async def create_review(review):
    review_dict = review.dict()
    result = await reviews_collection.insert_one(review_dict)
    review_dict["id"] = str(result.inserted_id)  # add id
    return review_dict

async def get_review(review_id: str):
    doc = await reviews_collection.find_one({"_id": ObjectId(review_id)})
    if doc:
        doc["id"] = str(doc["_id"])  # convert _id to id
        return doc
    return None


async def get_reviews_by_user(user_id: str):
    cursor = reviews_collection.find({"user_id": user_id})
    results = []
    async for doc in cursor:
        doc["id"] = str(doc["_id"])
        results.append(doc)
    return results


async def update_review(review_id: str, review_data: ReviewUpdate):
    update_data = {k: v for k, v in review_data.dict().items() if v is not None}
    await reviews_collection.update_one({"_id": ObjectId(review_id)}, {"$set": update_data})
    return await get_review(review_id)

