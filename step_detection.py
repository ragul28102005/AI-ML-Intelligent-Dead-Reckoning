
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

# 1. Read real phone walking data
data = pd.read_csv("sensor_data/walking_sensor_data.csv")

# 2. Get acceleration magnitude
acceleration = data["Absolute acceleration (m/s^2)"]

# 3. Smooth acceleration signal
smooth = acceleration.rolling(
    window=20,
    center=True,
    min_periods=1
).mean()

# 4. Detect walking peaks
peaks, properties = find_peaks(
    smooth,
    distance=100,
    prominence=0.8
)

# 5. Display results
print("WALKING STEP DETECTION")
print("=" * 40)

print("Total sensor records:", len(data))
print("Detected acceleration peaks:", len(peaks))

print("\nFirst 10 detected peak times:")

for peak in peaks[:10]:
    print(round(data["Time (s)"].iloc[peak], 3), "seconds")

print("\nStep detection completed!")

# 6. Plot acceleration graph
plt.figure(figsize=(14, 6))

plt.plot(
    data["Time (s)"],
    smooth,
    label="Smoothed Acceleration"
)

# Mark detected peaks
plt.scatter(
    data["Time (s)"].iloc[peaks],
    smooth.iloc[peaks],
    color="red",
    s=20,
    label="Detected Peaks"
)

plt.title("Real Walking Step Detection")
plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")

plt.legend()
plt.grid(True)
plt.tight_layout()

# 7. Display graph
plt.show()

print("\nWalking step detection graph completed!")
