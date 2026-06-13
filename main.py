import random
import csv
import time
from datetime import datetime

SAFE_LAT = 21.1458
SAFE_LON = 79.0882

GEOFENCE_RADIUS = 0.01

print("Vehicle Tracking System Started")
print("Press CTRL + C to Stop\n")

while True:

    latitude = SAFE_LAT + random.uniform(-0.02, 0.02)
    longitude = SAFE_LON + random.uniform(-0.02, 0.02)

    inside_lat = abs(latitude - SAFE_LAT) <= GEOFENCE_RADIUS
    inside_lon = abs(longitude - SAFE_LON) <= GEOFENCE_RADIUS

    if inside_lat and inside_lon:
        status = "SAFE"
        led = "GREEN LED ON"
        buzzer = "BUZZER OFF"

    else:
        status = "THEFT ALERT"
        led = "RED LED ON"
        buzzer = "BUZZER ON"

    maps_link = f"https://maps.google.com/?q={latitude},{longitude}"

    timestamp = datetime.now()

    print("\n==============================")
    print("Time:", timestamp)
    print("Latitude:", latitude)
    print("Longitude:", longitude)
    print("Status:", status)
    print("LED:", led)
    print("Buzzer:", buzzer)
    print("Google Maps:", maps_link)

    with open("vehicle_log.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            timestamp,
            latitude,
            longitude,
            status
        ])

    print("Data Saved Successfully")

    time.sleep(5)