import numpy as np
import pandas as pd

print("Welcome to DisasterSense Nepal")

data={
    "Disaster": ["Flood", "Landslide", "Flood"],
    "District": ["Chitwan", "Sindhupalchowk", "Kailali"],
    "Severity": ["High", "Medium", "High"]
}

df = pd.DataFrame(data)

print("\nSample Disaster Records:")
print(df)

print("\nDisaster Count:")
print(df["Disaster"].value_counts())