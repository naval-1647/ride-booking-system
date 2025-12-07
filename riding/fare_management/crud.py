from .models import FareEstimate, Payment
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
import uuid

client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["ride_booking"]
fare_collection = db["fares"]
payment_collection = db["payments"]

# ---------- Utils ----------
def calculate_surge_multiplier():
    now = datetime.now()
    hour = now.hour
    # Example: peak hours 8-10am and 5-8pm -> 1.5x fare
    if 8 <= hour <= 10 or 17 <= hour <= 20:
        return 1.5
    return 1.0

def calculate_total_fare(distance_km: float, base_fare: float, per_km_rate: float, passengers: int = 1):
    surge = calculate_surge_multiplier()
    total_fare = (base_fare + distance_km * per_km_rate) * surge
    fare_per_person = total_fare / passengers
    return total_fare, fare_per_person

# ---------- Fare CRUD ----------
async def create_fare(ride_id: str, distance_km: float, base_fare: float, per_km_rate: float, passengers: int = 1):
    total_fare, fare_per_person = calculate_total_fare(distance_km, base_fare, per_km_rate, passengers)
    fare = FareEstimate(
        ride_id=ride_id,
        distance_km=distance_km,
        base_fare=base_fare,
        per_km_rate=per_km_rate,
        total_fare=total_fare,
        fare_per_person=fare_per_person,
        passengers=passengers
    )
    result = await fare_collection.insert_one(fare.dict())
    fare_dict = fare.dict()
    fare_dict["_id"] = str(result.inserted_id)
    return fare_dict

async def get_all_fares():
    docs = await fare_collection.find().to_list(100)
    for doc in docs:
        doc["_id"] = str(doc["_id"])
    return docs

# ---------- Payment CRUD ----------
async def create_payment(ride_id: str, user_id: str, amount: float, method: str = "cash"):
    payment = Payment(
        payment_id=str(uuid.uuid4()),
        ride_id=ride_id,
        user_id=user_id,
        amount=amount,
        method=method,
        status="pending",
        created_at=datetime.utcnow()
    )
    result = await payment_collection.insert_one(payment.dict())
    payment_dict = payment.dict()
    payment_dict["_id"] = str(result.inserted_id)
    return payment_dict

async def create_split_payments(ride_id: str, user_ids: list, total_fare: float):
    per_person_amount = total_fare / len(user_ids)
    payments = []
    for user_id in user_ids:
        payment = await create_payment(ride_id, user_id, per_person_amount, method="split")
        payments.append(payment)
    return payments

async def get_all_payments():
    docs = await payment_collection.find().to_list(100)
    for doc in docs:
        doc["_id"] = str(doc["_id"])
    return docs

async def update_payment_status(payment_id: str, status: str):
    result = await payment_collection.update_one(
        {"payment_id": payment_id}, 
        {"$set": {"status": status}}
    )
    return result.modified_count
