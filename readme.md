# ⚡ Smart Energy Monitoring & Analytics System

A software-based **Smart Energy Monitoring System** developed using Python that simulates
electrical energy consumption and provides real-time monitoring, analytics,
alerts, and visualization through a professional desktop dashboard.

This project demonstrates **embedded systems concepts, IoT-oriented architecture,
and industrial HMI design** without requiring physical hardware components.

---

## 🚀 Features

### Real-Time Monitoring
- Live display of Voltage, Current, Power, and Energy
- Industrial-style gauges and meters
- Continuously updating real-time graphs

### Smart Analytics
- Historical data view with selectable ranges (Last 60 / 120 / 300 samples)
- Energy consumption tracking
- Real-time electricity cost estimation based on configurable tariff

### Alerts & Alarms
- High power threshold alert
- High current threshold alert
- Visual load status indicator (Normal / Medium / High)

### Visualization
- Multi-graph analytics view:
  - Power vs Time
  - Voltage vs Time
  - Current vs Time
- Clean and uncluttered industrial dashboard layout

### Controls
- Start / Pause monitoring
- Export logged data as CSV
- Clear recorded data safely

---

## 🖥 System Architecture

The system follows a modular producer–consumer architecture:

- The **Energy Simulator** acts as a virtual data source that generates realistic
  electrical parameters such as voltage, current, power, and energy.
- Generated data is continuously logged into a **CSV file**, which serves as a
  lightweight data exchange layer.
- The **Dashboard Application** reads the CSV file in real time and performs:
  - Live parameter monitoring
  - Gauge and meter visualization
  - Alert and alarm evaluation
  - Historical data analysis
  - Energy cost calculation

This architecture allows the simulator to be replaced easily with real-time
sensor data from microcontrollers such as **Arduino or ESP32** without changing
the dashboard logic.

---

## 🛠 Technologies Used

- Python 3
- Tkinter (GUI development)
- Pandas (Data processing)
- Matplotlib (Data visualization)

---


