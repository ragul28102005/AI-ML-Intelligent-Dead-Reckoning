
import pandas as pd

file_path = "sensor_data/walking_sensor_data.csv"

data = pd.read_csv(file_path)

print("REAL WALKING SENSOR DATA")
print("=" * 40)

print("\nTotal walking records:", len(data))

print("\nColumn names:")
print(data.columns.tolist())

print("\nFirst 10 walking records:")
print(data.head(10))

print("\nMissing values:")
print(data.isnull().sum())

print("\nWalking sensor statistics:")
print(data.describe())

print("\nWalking sensor data reading completed!")
