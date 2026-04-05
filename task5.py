# PRODIGY_DS_05 - Task 5
# Traffic Accident Analysis

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset (use only part of data)
df = pd.read_csv("US_Accidents_March23.csv", nrows=100000)

print(df.head())

# Convert time column
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')

# Extract hour
df['Hour'] = df['Start_Time'].dt.hour

# ---------------------------
# Accidents by Hour
# ---------------------------
plt.figure()
df['Hour'].value_counts().sort_index().plot(kind='bar')
plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.ylabel("Count")
plt.savefig("accidents_by_hour.png")
plt.show()

# ---------------------------
# Weather Conditions
# ---------------------------
plt.figure()
df['Weather_Condition'].value_counts().head(10).plot(kind='bar')
plt.title("Top Weather Conditions")
plt.xticks(rotation=45)
plt.savefig("weather_conditions.png")
plt.show()

# ---------------------------
# Severity
# ---------------------------
plt.figure()
df['Severity'].value_counts().plot(kind='bar')
plt.title("Accident Severity")
plt.savefig("severity.png")
plt.show()

print("✅ Task 5 completed successfully!")