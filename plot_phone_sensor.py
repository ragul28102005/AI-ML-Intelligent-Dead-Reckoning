
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("sensor_data/walking_sensor_data.csv")

time = data["Time (s)"]
x = data["Linear Acceleration x (m/s^2)"]
y = data["Linear Acceleration y (m/s^2)"]
z = data["Linear Acceleration z (m/s^2)"]

plt.figure(figsize=(14, 7))

plt.plot(time, x, label="X Axis")
plt.plot(time, y, label="Y Axis")
plt.plot(time, z, label="Z Axis")

plt.title("Real Walking Sensor Data")
plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

print("Real walking sensor graph completed!")
