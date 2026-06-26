import pandas as pd
import random

symptoms = [
    "Battery temperature reached 60°C",
    "Battery swollen after charging",
    "Rapid voltage drop during flight",
    "Flight duration reduced by 40%",
]

causes = [
    "Cell imbalance",
    "Overcharging",
    "High internal resistance",
    "Excessive current draw",
]

corrective = [
    "Replace battery pack",
    "Discard damaged battery",
    "Inspect battery terminals",
    "Reduce payload weight",
]

preventive = [
    "Balance battery every 5 cycles",
    "Use smart charger",
    "Check battery health every 20 flights",
    "Monitor discharge current",
]

data = []

for i in range(1, 21):
    data.append([
        f"BAT-{i:03}",
        "Battery",
        random.choice(symptoms),
        random.choice(causes),
        random.choice(corrective),
        random.choice(preventive)
    ])

df = pd.DataFrame(data, columns=[
    "Incident_ID",
    "Subsystem",
    "Symptoms",
    "Cause",
    "Corrective_Action",
    "Preventive_Action"
])

df.to_csv("data/incident_reports/uav_incidents.csv", index=False)

print("CSV created successfully!")