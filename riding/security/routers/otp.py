from fastapi import APIRouter, HTTPException
from datetime import datetime, timedelta
from .. import schemas, utils, database, models

router = APIRouter(prefix="/otp", tags=["Ride OTP"])

@router.post("/request", response_model=schemas.OTPResponse)
async def request_otp(data: schemas.OTPRequest, user_id: str = "123"):
    code = utils.generate_otp()
    expires_at = datetime.utcnow() + timedelta(minutes=utils.OTP_TTL_MINUTES)

    otp_doc = {
        "ride_id": data.ride_id,
        "rider_id": user_id,
        "code": code,
        "phone": data.phone,
        "verified": False,
        "expires_at": expires_at
    }

    # upsert: update if ride_id exists, otherwise insert
    await database.db[models.RIDE_OTP_COLLECTION].update_one(
        {"ride_id": data.ride_id},
        {"$set": otp_doc},
        upsert=True
    )

    utils.send_sms(data.phone, f"Your ride start OTP is {code}. Valid for {utils.OTP_TTL_MINUTES} min.")
    return {"detail": "OTP sent", "expires_at": expires_at}

@router.post("/verify")
async def verify_otp(data: schemas.OTPVerify, user_id: str = "123"):
    otp = await database.db[models.RIDE_OTP_COLLECTION].find_one({"ride_id": data.ride_id, "rider_id": user_id})
    if not otp:
        raise HTTPException(status_code=404, detail="OTP not found")

    if datetime.utcnow() > otp["expires_at"]:
        raise HTTPException(status_code=400, detail="OTP expired")

    if otp["code"] != data.code:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    await database.db[models.RIDE_OTP_COLLECTION].update_one(
        {"_id": otp["_id"]}, {"$set": {"verified": True}}
    )
    return {"detail": "OTP verified"}
