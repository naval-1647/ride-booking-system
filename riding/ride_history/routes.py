from fastapi import APIRouter, HTTPException
from typing import List
from .schemas import RideResponse
from .services import get_completed_rides, repeat_completed_ride, get_ride_by_id


from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from datetime import datetime
import os
from .services import get_ride_by_id
router = APIRouter()

@router.get("/ride-history", response_model=List[RideResponse])
async def ride_history(rider_id: int):
    rides = await get_completed_rides(rider_id)
    return rides

@router.post("/repeat-ride/{ride_id}", response_model=RideResponse)
async def repeat_ride(ride_id: int):
    new_ride = await repeat_completed_ride(ride_id)
    if not new_ride:
        raise HTTPException(status_code=404, detail="Completed ride not found")
    return new_ride





@router.get("/ride-invoice/{ride_id}")
async def ride_invoice(ride_id: int):
    # Fetch ride from DB
    ride = await get_ride_by_id(ride_id)
    if not ride or ride.status != "completed":
        raise HTTPException(status_code=404, detail="Completed ride not found")
    
    # Ensure ride.date exists and is a datetime object
    ride_date = ride.date
    if ride_date is None:
        raise HTTPException(status_code=500, detail="Ride completion date not found")
    if isinstance(ride_date, str):
        ride_date = datetime.fromisoformat(ride_date)
    
    # Format date for display
    formatted_date = ride_date.strftime("%d %B %Y, %I:%M %p")
    
    # Optionally generate a PDF invoice
    pdf_path = f"invoices/ride_{ride.ride_id}.pdf"
    os.makedirs("invoices", exist_ok=True)
    from reportlab.pdfgen import canvas
    pdf = canvas.Canvas(pdf_path)
    pdf.drawString(50, 750, f"Ride Invoice")
    pdf.drawString(50, 720, f"Ride ID: {ride.ride_id}")
    pdf.drawString(50, 700, f"Fare: ₹{ride.fare}")
    pdf.drawString(50, 680, f"Pickup: {ride.pickup}")
    pdf.drawString(50, 660, f"Drop: {ride.drop}")
    pdf.drawString(50, 640, f"Date: {formatted_date}")  # ✅ show real ride date
    pdf.save()
    
    # Return PDF file as response
    return FileResponse(pdf_path, media_type="application/pdf", filename=f"ride_{ride.ride_id}.pdf")
