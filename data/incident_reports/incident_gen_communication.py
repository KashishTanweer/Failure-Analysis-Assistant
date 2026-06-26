communication_cases = [

{
"symptom":"RSSI dropped below threshold",
"cause":"Damaged antenna",
"corrective":"Replace antenna",
"preventive":"Inspect antenna every 30 flights"
},

{
"symptom":"Telemetry disconnected mid-flight",
"cause":"Loose telemetry cable",
"corrective":"Reconnect cable",
"preventive":"Check cable connections"
},

{
"symptom":"Packet loss exceeded 40%",
"cause":"RF interference",
"corrective":"Change communication channel",
"preventive":"Perform spectrum analysis"
},

{
"symptom":"Ground station lost connection",
"cause":"Telemetry module overheating",
"corrective":"Replace telemetry module",
"preventive":"Monitor module temperature"
},

{
"symptom":"Delayed command response",
"cause":"Weak radio signal",
"corrective":"Increase transmission power",
"preventive":"Verify antenna alignment"
},

{
"symptom":"Intermittent communication loss",
"cause":"Damaged coaxial cable",
"corrective":"Replace coaxial cable",
"preventive":"Inspect cable every 50 flights"
}

]

import pandas as pd
import random

data = []

for i in range(1, 21):
    case = random.choice(communication_cases)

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

df.to_csv("data/incident_reports/communication_incidents.csv", index=False)