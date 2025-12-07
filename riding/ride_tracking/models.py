from datetime import datetime
from typing import Dict

# ride_id → tracking info
ride_tracking_db: Dict[str, dict] = {}

# ride_id → list of SOS alerts
sos_alerts_db: Dict[str, list] = {}
