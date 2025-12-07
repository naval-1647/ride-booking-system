from datetime import datetime

# Example surge pricing
def calculate_surge_multiplier():
    now = datetime.now()
    hour = now.hour
    # 8-10am and 5-8pm peak hours -> 1.5x fare
    if 8 <= hour <= 10 or 17 <= hour <= 20:
        return 1.5
    return 1.0

# Calculate total fare
def calculate_total_fare(distance_km: float, base_fare: float, per_km_rate: float, passengers: int = 1):
    surge = calculate_surge_multiplier()
    total_fare = (base_fare + distance_km * per_km_rate) * surge
    if passengers > 1:
        # Split fare among passengers
        total_fare_per_person = total_fare / passengers
        return total_fare, total_fare_per_person
    return total_fare, total_fare
