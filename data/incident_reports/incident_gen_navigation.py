navigation_cases = [

{
"symptom":"Satellite count dropped from 15 to 4",
"cause":"Loose antenna connector",
"corrective":"Reconnect antenna cable",
"preventive":"Inspect connectors every 25 flights"
},

{
"symptom":"GPS unavailable during takeoff",
"cause":"Damaged GPS antenna",
"corrective":"Replace antenna",
"preventive":"Inspect antenna before each mission"
},

{
"symptom":"Position drifted by 10 meters",
"cause":"Multipath interference",
"corrective":"Relocate GPS module",
"preventive":"Avoid metallic obstructions"
},

{
"symptom":"RTL mode activated unexpectedly",
"cause":"GNSS signal blockage",
"corrective":"Move to open environment",
"preventive":"Check satellite visibility"
},

{
"symptom":"Compass variance warning",
"cause":"Magnetic interference",
"corrective":"Recalibrate compass",
"preventive":"Keep GPS away from power cables"
},

{
"symptom":"No satellites detected",
"cause":"Disconnected GPS cable",
"corrective":"Reconnect cable",
"preventive":"Secure cable using clamps"
}

]

import pandas as pd
import random

data = []

for i in range(1, 21):
    case = random.choice(navigation_cases)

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

df.to_csv("data/incident_reports/navigation_incidents.csv", index=False)