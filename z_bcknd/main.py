import pandas as pd
from attack_simulator import apply_replay_attack
from voyage_player import play_voyage


# 🔹 Load data
df = pd.read_csv("final_dataset.csv")

df["base_date_time"] = pd.to_datetime(df["base_date_time"], errors="coerce")
df = df.dropna(subset=["base_date_time"])

df["date"] = df["base_date_time"].dt.date


# 🔹 Select ship
target_ship = 367047270
ship = df[df["mmsi"] == target_ship].copy()

grouped = ship.groupby("date")

print("Total days available:", len(grouped))


# 🔹 Select one day
selected_date = list(grouped.groups.keys())[0]
day_data = grouped.get_group(selected_date).copy()

day_data = day_data.sort_values("base_date_time").reset_index(drop=True)

print("\nSelected Date:", selected_date)
print("Points in this day:", len(day_data))


# 🔥 APPLY REPLAY ATTACK
day_data = apply_replay_attack(
    day_data,
    start_src=20,
    start_dest=200,
    length=30
)

print("\n🚨 ATTACK INJECTED: REPLAY 🚨\n")


# 🔹 Run
play_voyage(day_data, delay=0)