import pandas as pd
import random
import time
from datetime import datetime
import os

FILENAME = "live_energy_data.csv"
INTERVAL_SEC = 2   # 1 minute interval

# Create file if not exists
if not os.path.exists(FILENAME):
    df = pd.DataFrame(columns=[
        "Timestamp", "Voltage(V)", "Current(A)",
        "Power(W)", "Energy(kWh)"
    ])
    df.to_csv(FILENAME, index=False)

print("🔴 Live Energy Simulation Started...")

while True:
    now = datetime.now()
    hour = now.hour

    # Voltage fluctuation
    voltage = random.uniform(210, 240)

    # Load profile
    if 6 <= hour < 10:
        current = random.uniform(1.5, 3.5)
    elif 18 <= hour < 23:
        current = random.uniform(2.5, 6.0)
    elif 23 <= hour or hour < 5:
        current = random.uniform(0.3, 1.2)
    else:
        current = random.uniform(0.8, 2.0)

    power = voltage * current
    energy = (power / 1000) * (INTERVAL_SEC / 3600)

    row = {
        "Timestamp": now,
        "Voltage(V)": round(voltage, 2),
        "Current(A)": round(current, 2),
        "Power(W)": round(power, 2),
        "Energy(kWh)": round(energy, 5)
    }

    df = pd.DataFrame([row])
    df.to_csv(FILENAME, mode='a', header=False, index=False)

    print(f"Logged @ {now} | Power: {round(power,2)} W")

    time.sleep(INTERVAL_SEC)
