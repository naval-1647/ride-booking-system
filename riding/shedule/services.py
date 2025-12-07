from riding.core.database import db
from datetime import datetime, timedelta
from riding.core.notifications import send_sms


# ------------------------------
# Schedule ID
# ------------------------------
def get_next_schedule_id():
    counter = db["counters"].find_one_and_update(
        {"_id": "schedule_id"},
        {"$inc": {"seq": 1}},
        upsert=True,
        return_document=True
    )
    return counter["seq"]

# ------------------------------
# Create Scheduled Ride
# ------------------------------
def create_schedule(data):
    schedule_id = get_next_schedule_id()
    db["schedules"].insert_one({
        "schedule_id": schedule_id,
        "rider_id": data.rider_id,
        "pickup": {"lat": data.pickup_lat, "lon": data.pickup_lon},
        "drop": {"lat": data.drop_lat, "lon": data.drop_lon},
        "ride_type": data.ride_type,
        "scheduled_time": data.scheduled_time,
        "status": "scheduled"
    })
    return schedule_id

# ------------------------------
# Notification for Upcoming Rides
# ------------------------------


def notify_upcoming_rides():
    now = datetime.utcnow()
    soon = now + timedelta(minutes=15)
    upcoming = db["scheduled_rides"].find({
        "status": "scheduled",
        "scheduled_time": {"$gte": now, "$lte": soon}
    })

    for ride in upcoming:
        rider_id = ride['rider_id']
        # Fetch rider phone
        rider = db["riders"].find_one({"id": rider_id})
        if rider and "phone" in rider:
            message = f"Reminder: Your ride (ID: {ride['schedule_id']}) is scheduled at {ride['scheduled_time']}."
            send_sms(rider["phone"], message)
            print(f"SMS sent to rider {rider_id}")
