from fastapi import APIRouter
from datetime import datetime
from .. import schemas, utils, database, models

router = APIRouter(prefix="/sos", tags=["SOS"])

@router.post("/send")
async def send_sos(data: schemas.SOSRequest, user_id: str = "123"):
    utils.send_sos_alert(data.ride_id, user_id, data.latitude, data.longitude, data.note)

    sos_doc = {
        "ride_id": data.ride_id,
        "triggered_by": user_id,
        "latitude": data.latitude,
        "longitude": data.longitude,
        "note": data.note,
        "created_at": datetime.utcnow()
    }

    await database.db[models.SOS_ALERT_COLLECTION].insert_one(sos_doc)
    return {"detail": "SOS alert sent"}
