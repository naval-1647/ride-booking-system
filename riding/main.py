
from fastapi import FastAPI, Depends
import asyncio
import uvicorn

# -------------------
# Import Routers
# -------------------
from riding.auth.routes import router as auth_router
from riding.riders.routes import router as riders_router
from riding.drivers.routes import router as drivers_router
from riding.realtime_location.routes import router as realtime_location_router
from riding.bookingride import routes as booking_routes
from riding.shedule.routes import router as schedule_router
from riding.fare_management.routes import router as fare_router
from riding.ride_notifications.routes import router as notifications_router
from riding.ride_tracking.routes import router as tracking_router
from riding.ride_history.routes import router as history_router
from riding.routes import chat, call
from riding.reviews.routes import router as review_router
from riding.security.routers import otp, sos
from riding.admin_panel.routes import router as admin_router

# JWT Dependency
from riding.auth.dependencies import get_current_user

# Background task
from riding.shedule.services import notify_upcoming_rides

# -------------------
# Initialize FastAPI app
# -------------------
app = FastAPI(title="RIDE BOOKING SYSTEM API")


# Public routes (no JWT required)
app.include_router(auth_router, prefix="/auth", tags=["Auth"])

# Protected routes (JWT required)
protected_dependency = [Depends(get_current_user)]

app.include_router(riders_router, prefix="/riders", tags=["Riders"], dependencies=protected_dependency)
app.include_router(drivers_router, prefix="/drivers", tags=["Drivers"], dependencies=protected_dependency)
app.include_router(realtime_location_router, dependencies=protected_dependency)
app.include_router(booking_routes.router, dependencies=protected_dependency)
app.include_router(schedule_router, prefix="/schedule", tags=["Schedule Rides"], dependencies=protected_dependency)
app.include_router(fare_router, prefix="/fare", tags=["Fare & Payment"], dependencies=protected_dependency)
app.include_router(notifications_router, prefix="/notifications", tags=["Notifications"], dependencies=protected_dependency)
app.include_router(tracking_router, prefix="/ride-tracking", tags=["Ride Tracking"], dependencies=protected_dependency)  
app.include_router(history_router, prefix="/ride-history", tags=["Ride History"], dependencies=protected_dependency)
app.include_router(chat.router, prefix="/chat", tags=["Chat"], dependencies=protected_dependency)
app.include_router(call.router, prefix="/call", tags=["Call"], dependencies=protected_dependency)
app.include_router(review_router, dependencies=protected_dependency)
app.include_router(otp.router, dependencies=protected_dependency)
app.include_router(sos.router, dependencies=protected_dependency)
app.include_router(admin_router, prefix="/admin", tags=["Admin Panel"], dependencies=protected_dependency)

# -------------------
# Root endpoint
# -------------------
@app.get("/")
def root():
    return {"message": "WELCOME TO THE RIDEBOOKING SYSTEM"}

# -------------------
# Background task: Ride notifications
# -------------------
async def run_notifications():
    while True:
        try:
            notify_upcoming_rides()  # no await if sync
        except Exception as e:
            print(f"Error in notification task: {e}")
        await asyncio.sleep(60)
  # run every 60s

@app.on_event("startup")
async def startup_event():
    """Start background tasks when app starts"""
    asyncio.create_task(run_notifications())

# -------------------
# Run server
# -------------------
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
