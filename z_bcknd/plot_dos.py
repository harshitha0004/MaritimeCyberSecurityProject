import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("final_dataset.csv")
df["base_date_time"] = pd.to_datetime(df["base_date_time"])
df["date"] = df["base_date_time"].dt.date

ship = df[df["mmsi"] == 367047270]
selected_date = ship["date"].unique()[0]

ship_day = ship[ship["date"] == selected_date].copy()
ship_day = ship_day.sort_values("base_date_time").reset_index(drop=True)


def apply_dos_freeze(df, attack_index, duration=30):
    attacked = df.copy()

    lat = df.iloc[attack_index]["latitude"]
    lon = df.iloc[attack_index]["longitude"]

    for i in range(duration):
        if attack_index + i < len(attacked):
            attacked.iloc[attack_index + i, attacked.columns.get_loc("latitude")] = lat
            attacked.iloc[attack_index + i, attacked.columns.get_loc("longitude")] = lon

    return attacked


attack_index = 120

attacked = apply_dos_freeze(ship_day, attack_index, duration=30)


plt.figure(figsize=(8,6))

plt.plot(ship_day["longitude"], ship_day["latitude"],
         color='blue', alpha=0.3, label="Original")

plt.plot(attacked["longitude"], attacked["latitude"],
         color='red', label="DoS")

plt.scatter(attacked["longitude"][attack_index:attack_index+30],
            attacked["latitude"][attack_index:attack_index+30],
            color='black', label="Freeze")

plt.scatter(attacked.iloc[attack_index]["longitude"],
            attacked.iloc[attack_index]["latitude"],
            color='green', label="Start")

plt.legend()
plt.grid()
plt.title("DoS Attack")
plt.show()