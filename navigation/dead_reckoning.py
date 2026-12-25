
import math

print("AI-ML DEAD RECKONING SYSTEM")
print("=" * 40)

# Get starting GPS position
latitude = float(input("Enter starting latitude: "))
longitude = float(input("Enter starting longitude: "))

# Get movement details
distance = float(input("Enter distance in metres: "))
direction = float(input("Enter direction in degrees: "))

# Validate input
if not (-90 <= latitude <= 90):
    print("Error: Latitude must be between -90 and 90.")
elif not (-180 <= longitude <= 180):
    print("Error: Longitude must be between -180 and 180.")
elif distance < 0:
    print("Error: Distance cannot be negative.")
else:
    # Direction label
    direction = direction % 360

    if direction == 0:
        direction_name = "North"
    elif direction == 90:
        direction_name = "East"
    elif direction == 180:
        direction_name = "South"
    elif direction == 270:
        direction_name = "West"
    else:
        direction_name = "Other direction"

    # Convert degrees into radians
    lat1 = math.radians(latitude)
    lon1 = math.radians(longitude)
    bearing = math.radians(direction)

    # Earth's radius in metres
    earth_radius = 6371000

    # Calculate angular distance
    angular_distance = distance / earth_radius

    # Calculate new latitude
    lat2 = math.asin(
        math.sin(lat1) * math.cos(angular_distance)
        + math.cos(lat1) * math.sin(angular_distance)
        * math.cos(bearing)
    )

    # Calculate new longitude
    lon2 = lon1 + math.atan2(
        math.sin(bearing) * math.sin(angular_distance)
        * math.cos(lat1),
        math.cos(angular_distance)
        - math.sin(lat1) * math.sin(lat2)
    )

    # Convert radians into degrees
    new_latitude = math.degrees(lat2)
    new_longitude = math.degrees(lon2)

    # Normalize longitude
    new_longitude = (new_longitude + 180) % 360 - 180

    # Display result
    print("\nDEAD RECKONING RESULT")
    print("=" * 40)

    print("Starting Latitude:", latitude)
    print("Starting Longitude:", longitude)
    print("Distance:", distance, "metres")
    print("Direction:", direction, "degrees")
    print("Direction Name:", direction_name)

    print("----------------------------------------")

    print("New Latitude:", round(new_latitude, 8))
    print("New Longitude:", round(new_longitude, 8))

    print("\nPosition estimation completed!")
