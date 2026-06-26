battery_cases = [
    {
        "symptom": "Battery swollen after charging",
        "cause": "Overcharging",
        "corrective": "Discard damaged battery",
        "preventive": "Use smart charger"
    },

    {
        "symptom": "Rapid voltage drop during flight",
        "cause": "Cell imbalance",
        "corrective": "Replace battery pack",
        "preventive": "Balance battery every 5 cycles"
    },

    {
        "symptom": "Battery temperature reached 60°C",
        "cause": "Excessive current draw",
        "corrective": "Reduce payload weight",
        "preventive": "Monitor discharge current"
    },

    {
        "symptom": "Flight duration reduced by 40%",
        "cause": "High internal resistance",
        "corrective": "Replace battery pack",
        "preventive": "Check battery health every 20 flights"
    }
]
import pandas as pd
import random

data = []

for i in range(1, 21):
    case = random.choice(battery_cases)

    data.append([
        f"BAT-{i:03}",
        "Battery",
        case["symptom"],
        case["cause"],
        case["corrective"],
        case["preventive"]
    ])

df = pd.DataFrame(data, columns=[
    "Incident_ID",
    "Subsystem",
    "Symptoms",
    "Cause",
    "Corrective_Action",
    "Preventive_Action"
])

df.to_csv("data/incident_reports/battery_incidents.csv", index=False)