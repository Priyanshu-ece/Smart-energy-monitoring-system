import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os, shutil

# ================= CONFIG =================
FILENAME = "live_energy_data.csv"
MAX_POINTS = 60
TARIFF = 6.5        # ₹ per kWh
MAX_POWER = 2000    # Alert threshold
MAX_CURRENT = 8

running = True

# ================= WINDOW =================
root = tk.Tk()
root.title("Smart Energy Monitoring System")
root.geometry("1300x800")
root.configure(bg="#1e1e2f")

tk.Label(
    root,
    text="⚡ Smart Energy Monitoring & Analytics System",
    font=("Segoe UI", 24, "bold"),
    bg="#1e1e2f",
    fg="white"
).pack(pady=10)

# ================= MAIN LAYOUT =================
main = tk.Frame(root, bg="#1e1e2f")
main.pack(fill="both", expand=True)

left = tk.Frame(main, bg="#1e1e2f", width=380)
right = tk.Frame(main, bg="#1e1e2f")

left.pack(side="left", fill="y", padx=10)
right.pack(side="right", fill="both", expand=True, padx=10)

# ================= LEFT PANEL =================
def create_card(parent, title, color):
    frame = tk.Frame(parent, bg="#2a2a3d", padx=18, pady=12)
    tk.Label(
        frame, text=title, fg=color, bg="#2a2a3d",
        font=("Segoe UI", 14)
    ).pack()
    value = tk.Label(
        frame, text="--", fg="white", bg="#2a2a3d",
        font=("Segoe UI", 22, "bold")
    )
    value.pack()
    frame.pack(fill="x", pady=6)
    return value

val_v = create_card(left, "Voltage (V)", "#4fc3f7")
val_i = create_card(left, "Current (A)", "#81c784")
val_p = create_card(left, "Power (W)", "#ffb74d")
val_e = create_card(left, "Energy (kWh)", "#e57373")

# -------- Gauges --------
tk.Label(
    left, text="⚙ Live Meters",
    fg="white", bg="#1e1e2f",
    font=("Segoe UI", 16, "bold")
).pack(pady=10)

def create_gauge(label, maxv):
    tk.Label(
        left, text=label, fg="white",
        bg="#1e1e2f", font=("Segoe UI", 11)
    ).pack(anchor="w")
    bar = ttk.Progressbar(left, length=260, maximum=maxv)
    bar.pack(pady=4)
    return bar

g_v = create_gauge("Voltage", 260)
g_i = create_gauge("Current", 10)
g_p = create_gauge("Power", 3000)
g_e = create_gauge("Energy", 10)

# -------- Status --------
status = tk.Label(
    left, text="🟢 Normal Load",
    fg="#81c784", bg="#1e1e2f",
    font=("Segoe UI", 13, "bold")
)
status.pack(pady=8)

# -------- Cost --------
cost_label = tk.Label(
    left, text="💰 Cost: ₹ --",
    fg="white", bg="#1e1e2f",
    font=("Segoe UI", 13, "bold")
)
cost_label.pack(pady=5)

# -------- Controls --------
def toggle():
    global running
    running = not running

def export_csv():
    if not os.path.exists(FILENAME):
        return
    path = filedialog.asksaveasfilename(defaultextension=".csv")
    if path:
        shutil.copy(FILENAME, path)

def clear_data():
    if messagebox.askyesno("Confirm", "Clear all data?"):
        pd.DataFrame(
            columns=["Timestamp","Voltage(V)","Current(A)","Power(W)","Energy(kWh)"]
        ).to_csv(FILENAME, index=False)

tk.Button(left, text="▶ Start / Pause", width=22, command=toggle).pack(pady=4)
tk.Button(left, text="📤 Export Report", width=22, command=export_csv).pack(pady=4)
tk.Button(left, text="🧹 Clear Data", width=22, command=clear_data).pack(pady=4)

# ================= RIGHT PANEL =================
# -------- History Selector (FONT UPDATED) --------
history = tk.StringVar(value="Last 60")

history_box = ttk.Combobox(
    right,
    textvariable=history,
    values=["Last 60", "Last 120", "Last 300"],
    width=14,
    font=("Segoe UI", 12)
)
history_box.pack(anchor="ne", pady=8)

# -------- Tabs --------
tabs = ttk.Notebook(right)
tabs.pack(fill="both", expand=True)

def make_tab(title, color):
    tab = tk.Frame(tabs, bg="#1e1e2f")
    tabs.add(tab, text=title)

    fig, ax = plt.subplots(figsize=(7, 4))
    fig.patch.set_facecolor("#1e1e2f")
    ax.set_facecolor("#2a2a3d")

    ax.set_title(title, fontsize=16, color="white", pad=10)
    ax.set_xlabel("Samples", fontsize=12, color="white")
    ax.set_ylabel(title, fontsize=12, color="white")

    ax.tick_params(colors="white", labelsize=11)
    ax.grid(True, color="#444444")

    line, = ax.plot([], [], linewidth=2, color=color)

    canvas = FigureCanvasTkAgg(fig, tab)
    canvas.get_tk_widget().pack(fill="both", expand=True)

    return ax, line, canvas

ax_p, lp, cp = make_tab("Power (W)", "#ffb74d")
ax_v, lv, cv = make_tab("Voltage (V)", "#4fc3f7")
ax_i, li, ci = make_tab("Current (A)", "#81c784")

# ================= UPDATE LOOP =================
def update():
    try:
        if running and os.path.exists(FILENAME):
            df = pd.read_csv(FILENAME)
            if len(df) == 0:
                return

            last = df.iloc[-1]

            # Cards
            val_v.config(text=last["Voltage(V)"])
            val_i.config(text=last["Current(A)"])
            val_p.config(text=last["Power(W)"])
            val_e.config(text=last["Energy(kWh)"])

            # Gauges
            g_v["value"] = last["Voltage(V)"]
            g_i["value"] = last["Current(A)"]
            g_p["value"] = last["Power(W)"]
            g_e["value"] = last["Energy(kWh)"]

            # Alerts
            if last["Power(W)"] > MAX_POWER:
                status.config(text="🔴 HIGH POWER ALERT", fg="#ff5252")
            elif last["Current(A)"] > MAX_CURRENT:
                status.config(text="🟠 HIGH CURRENT ALERT", fg="#ffb74d")
            else:
                status.config(text="🟢 Normal Load", fg="#81c784")

            # Cost
            cost = df["Energy(kWh)"].sum() * TARIFF
            cost_label.config(text=f"💰 Cost: ₹ {cost:.2f}")

            # History window
            n = int(history.get().split()[1])
            d = df.tail(n)

            def plot(ax, line, y):
                x = range(len(y))
                line.set_data(x, y)
                ax.set_xlim(0, n)
                ax.set_ylim(y.min() * 0.9, y.max() * 1.1)

            plot(ax_p, lp, d["Power(W)"])
            plot(ax_v, lv, d["Voltage(V)"])
            plot(ax_i, li, d["Current(A)"])

            cp.draw()
            cv.draw()
            ci.draw()

    except Exception as e:
        print("Error:", e)

    root.after(1000, update)

update()
root.mainloop()
