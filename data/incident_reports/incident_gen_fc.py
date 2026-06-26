fc_cases = [

{
"symptom":"EKF divergence warning",
"cause":"IMU calibration error",
"corrective":"Recalibrate IMU",
"preventive":"Calibrate every 100 flights"
},

{
"symptom":"Unexpected Pixhawk reboot",
"cause":"Power supply fluctuation",
"corrective":"Replace power module",
"preventive":"Verify voltage before takeoff"
},

{
"symptom":"Altitude fluctuated by 5 meters",
"cause":"Barometer malfunction",
"corrective":"Replace barometer",
"preventive":"Inspect sensor monthly"
},

{
"symptom":"Compass variance warning",
"cause":"Magnetic interference",
"corrective":"Relocate compass",
"preventive":"Keep electronics away from compass"
},

{
"symptom":"Attitude estimate unstable",
"cause":"Loose IMU mounting",
"corrective":"Tighten mounting screws",
"preventive":"Inspect mounts every 20 flights"
},

{
"symptom":"Sensor timeout detected",
"cause":"Loose connector",
"corrective":"Reconnect sensor cable",
"preventive":"Inspect connectors periodically"
}

]

import pandas as pd
import random

data = []

for i in range(1, 21):
    case = random.choice(fc_cases)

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

df.to_csv("data/incident_reports/flight_Contr_incidents.csv", index=False)