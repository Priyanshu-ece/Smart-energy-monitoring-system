import pandas as pd
import matplotlib.pyplot as plt
import os
import time

FILENAME = "live_energy_data.csv"
MAX_POINTS = 50   # show only last 50 live points

plt.ion()
fig, ax = plt.subplots(figsize=(10, 5))
line, = ax.plot([], [], marker='o', linestyle='-')

ax.set_title("Live Power Consumption (W)")
ax.set_xlabel("Sample")
ax.set_ylabel("Power (W)")
ax.grid(True)

plt.show()

print("📊 Live Power Graph Started...")

while True:
    try:
        if os.path.exists(FILENAME):
            df = pd.read_csv(FILENAME)

            if len(df) > 1:
                # Take only last N points
                df_plot = df.tail(MAX_POINTS)

                # Use index as X axis (better for live plots)
                x = range(len(df_plot))
                y = df_plot["Power(W)"]

                line.set_data(x, y)

                ax.set_xlim(0, MAX_POINTS)
                ax.set_ylim(y.min() * 0.9, y.max() * 1.1)

                plt.draw()
                plt.pause(0.5)

    except Exception as e:
        print("Error:", e)

    time.sleep(0.5)
