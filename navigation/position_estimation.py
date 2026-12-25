
import math

# Starting GPS location
latitude = 10.9601
longitude = 78.0766

# Movement details
distance = 1.78
direction = 270 # South

# Earth's radius in metres
earth_radius = 6371000

# Convert degrees into radians
lat1 = math.radians(latitude)
lon1 = math.radians(longitude)
bearing = math.radians(direction)

# Calculate new position
angular_distance = distance / earth_radius

lat2 = math.asin(
    math.sin(lat1) * math.cos(angular_distance)
    + math.cos(lat1) * math.sin(angular_distance)
    * math.cos(bearing)
)

lon2 = lon1 + math.atan2(
    math.sin(bearing) * math.sin(angular_distance)
    * math.cos(lat1),
    math.cos(angular_distance)
    - math.sin(lat1) * math.sin(lat2)
)

# Convert back to degrees
new_latitude = math.degrees(lat2)
new_longitude = math.degrees(lon2)

print("POSITION ESTIMATION")
print("=" * 40)

print("Starting Latitude:", latitude)
print("Starting Longitude:", longitude)

print("Distance:", distance, "metres")
print("Direction:", direction, "degrees")

print("----------------------------------------")

print("New Latitude:", round(new_latitude, 8))
print("New Longitude:", round(new_longitude, 8))

print("Position estimation completed!")
