from collections import deque
import math


# 🔹 Haversine
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )

    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))


# 🔹 Base anomaly (physics)
def detect_anomaly(previous, current):

    dist = haversine(
        previous["latitude"], previous["longitude"],
        current["latitude"], current["longitude"]
    )

    expected = previous["sog"] * (1 / 60.0)

    speed_score = min(abs(dist - expected), 1)
    heading_score = abs(previous["cog"] - current["cog"]) / 360
    path_score = min(dist / 4, 1)

    anomaly_score = (
        0.6 * speed_score +
        0.2 * heading_score +
        0.6 * path_score
    )

    return 1 if anomaly_score > 0.25 else 0


# 🔥 NEW: Replay detection
def detect_replay(current, history):

    coord = (
        round(current["latitude"], 4),
        round(current["longitude"], 4)
    )

    if coord in history:
        return 1

    history.add(coord)
    return 0


# 🔹 Simulation
def play_voyage(df, delay=0):

    window = deque(maxlen=30)
    total_anomalies = 0
    history = set()

    print("\nStarting simulation...\n")

    for i in range(1, len(df)):

        previous = df.iloc[i - 1]
        current = df.iloc[i]

        # 🔹 Base physics detection
        base_flag = detect_anomaly(previous, current)

        # 🔥 Replay detection
        replay_flag = detect_replay(current, history)

        # 🔹 Combine
        anomaly = 1 if (base_flag or replay_flag) else 0

        window.append(anomaly)
        total_anomalies += anomaly

        # 🔹 Sliding window risk
        risk = sum(window) / len(window) if len(window) > 0 else 0

        # 🔹 Checkpoints
        if i % 50 == 0:
            print(f"--- CHECKPOINT {i} ---")
            print(f"Risk: {round(risk, 3)}")

    print("\n================ FINAL SUMMARY ================")
    print(f"Total Points: {len(df)}")
    print(f"Total Anomalies: {total_anomalies}")
    print(f"Final Risk: {round(risk, 3)}")