import pandas as pd
import matplotlib.pyplot as plt
import math
from attack_simulator import apply_drift
from detection_engine import detect_anomaly


# 🔹 Load data
df = pd.read_csv("final_dataset.csv")
df["base_date_time"] = pd.to_datetime(df["base_date_time"], errors="coerce")
df = df.dropna(subset=["base_date_time"])

df["date"] = df["base_date_time"].dt.date

# 🔹 Select ship
target_ship = 367047270
ship = df[df["mmsi"] == target_ship].copy()
ship = ship.sort_values("base_date_time").reset_index(drop=True)

# 🔹 Select one day
grouped = ship.groupby("date")
selected_date = list(grouped.groups.keys())[0]

ship_day = grouped.get_group(selected_date).copy()
ship_day = ship_day.sort_values("base_date_time").reset_index(drop=True)

print("Selected Date:", selected_date)
print("Points:", len(ship_day))


# 🔹 Attack setup
attack_start_index = 100
attack_end_index = 200

attacked = ship_day.copy()

# 🔹 Direction
base_prev = ship_day.iloc[attack_start_index - 1]
base_curr = ship_day.iloc[attack_start_index]

dx = base_curr["longitude"] - base_prev["longitude"]
dy = base_curr["latitude"] - base_prev["latitude"]

mag = math.sqrt(dx**2 + dy**2)

base_dx = dx / mag
base_dy = dy / mag


# 🔹 Storage
anomaly_list = []
risk_list = []

prev_point = None


# 🔹 Simulation loop
for i in range(len(ship_day)):

    current = ship_day.iloc[i].copy()

    # 🔥 Apply drift attack
    if attack_start_index <= i <= attack_end_index:
        current = apply_drift(current, i, attack_start_index, base_dx, base_dy)

    attacked.iloc[i] = current

    # 🔹 Detection
    if prev_point is None:
        anomaly_list.append(0)
        risk_list.append(0)
        prev_point = current
        continue

    # 🔥 IMPORTANT FIX (pass original)
    original_point = ship_day.iloc[i]

    raw_anomaly = detect_anomaly(prev_point, current, original_point)

    cleaned = [bool(x) for x in raw_anomaly]
    anomaly = int(sum(cleaned) >= 1)

    anomaly_list.append(anomaly)

    # 🔥 Sliding window risk
    window_size = 20

    if len(anomaly_list) < window_size:
        risk = sum(anomaly_list) / len(anomaly_list)
    else:
        recent = anomaly_list[-window_size:]
        risk = sum(recent) / window_size

    risk_list.append(risk)

    prev_point = current


# 📊 GRAPH 1 — Anomaly Density (CLEAN + PROFESSIONAL)

plt.figure()

# 🔥 Detect start of anomaly segments
anomaly_starts = []

for i in range(1, len(anomaly_list)):
    if anomaly_list[i] == 1 and anomaly_list[i-1] == 0:
        anomaly_starts.append(i)

# 🔥 Plot only segment starts
plt.scatter(anomaly_starts, [1]*len(anomaly_starts), s=50)

# Attack markers
plt.axvline(x=attack_start_index, linestyle='--', label="Attack Start")
plt.axvline(x=attack_end_index, linestyle='--', label="Attack End")

plt.title("Anomaly Events (Segment Starts)")
plt.xlabel("Time Index")
plt.ylabel("Anomaly")

plt.ylim(0, 1.2)

plt.legend()
plt.grid()

plt.show()

# 📊 GRAPH 2 — Risk (LINE + FILL)
plt.figure()

plt.plot(risk_list)
plt.fill_between(range(len(risk_list)), risk_list, alpha=0.3)

# 🔥 Risk zones (very nice visual touch)
plt.axhspan(0, 0.3, alpha=0.1)   # Low
plt.axhspan(0.3, 0.7, alpha=0.1) # Medium
plt.axhspan(0.7, 1.0, alpha=0.1) # High

plt.axvline(x=attack_start_index, linestyle='--', label="Attack Start")
plt.axvline(x=attack_end_index, linestyle='--', label="Attack End")

plt.title("Risk Score Over Time")
plt.xlabel("Time Index")
plt.ylabel("Risk Score")
plt.legend()
plt.grid()

plt.show()