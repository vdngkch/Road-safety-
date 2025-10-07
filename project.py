from twilio.rest import Client
from geopy.distance import geodesic
import time

# Twilio setup
ACCOUNT_SID = "AC874b9c00e1bd926b70038f2a2864ef45"
AUTH_TOKEN = "acaa1c5e06cdb5f54bde5d2850f4f44e"
FROM_PHONE = "+13313146187"  # Twilio number
TO_PHONE = "+919863547407"   # User's phone number

client = Client(ACCOUNT_SID, AUTH_TOKEN)

# Define target location (e.g. accident-prone zone)
ALERT_LOCATION = (28.7041, 77.1025)  # Example: Delhi coordinates
ALERT_RADIUS = 0.3  # in kilometers (300 meters)

# Simulated current location points
trip_points = [
    (28.7000, 77.0980),
    (28.7020, 77.1000),
    (28.7035, 77.1015),
    (28.7042, 77.1024),  # within 300 m — triggers SMS
    (28.7060, 77.1040)
]

alert_sent = False

for point in trip_points:
    distance_km = geodesic(point, ALERT_LOCATION).km
    print(f"Current location: {point}, Distance: {distance_km:.3f} km")

    if distance_km <= ALERT_RADIUS and not alert_sent:
        print("User is near alert zone — sending SMS...")
        message = client.messages.create(
            body="⚠️ You’re approaching a high-risk area. Please slow down.",
            from_=FROM_PHONE,
            to=TO_PHONE
        )
        print("SMS sent! SID:", message.sid)
        alert_sent = True

    time.sleep(3)  # simulate GPS update interval
