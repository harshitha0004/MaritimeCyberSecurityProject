import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("final_dataset.csv")
df["base_date_time"] = pd.to_datetime(df["base_date_time"])
df["date"] = df["base_date_time"].dt.date

ship = df[df["mmsi"] == 367047270]
selected_date = ship["date"].unique()[0]

ship_day = ship[ship["date"] == selected_date].copy()
ship_day = ship_day.sort_values("base_date_time").reset_index(drop=True)


def apply_replay_dynamic(df, attack_index, length=25):

    attacked = df.copy()

    start_src = max(0, attack_index - length)
    segment = df.iloc[start_src:attack_index][["latitude", "longitude"]].values

    for i in range(len(segment)):
        if attack_index + i < len(attacked):
            attacked.iloc[attack_index + i, attacked.columns.get_loc("latitude")] = segment[i][0]
            attacked.iloc[attack_index + i, attacked.columns.get_loc("longitude")] = segment[i][1]

    return attacked


attack_index = 120
length = 25

attacked = apply_replay_dynamic(ship_day, attack_index, length)


plt.figure(figsize=(8,6))

plt.plot(ship_day["longitude"], ship_day["latitude"],
         color='blue', alpha=0.3, label="Original")

plt.plot(attacked["longitude"][:attack_index],
         attacked["latitude"][:attack_index],
         color='red')

plt.plot([None], [None])  # break line

plt.plot(attacked["longitude"][attack_index:attack_index+length],
         attacked["latitude"][attack_index:attack_index+length],
         color='black', linewidth=4, label="Replay Segment")

plt.plot(attacked["longitude"][attack_index+length:],
         attacked["latitude"][attack_index+length:],
         color='red', label="Attacked")

plt.scatter(attacked.iloc[attack_index]["longitude"],
            attacked.iloc[attack_index]["latitude"],
            color='green', label="Replay Start")

plt.legend()
plt.grid()
plt.title("Replay Attack")
plt.show()