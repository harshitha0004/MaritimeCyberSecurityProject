import pandas as pd
import matplotlib.pyplot as plt

# 🔹 Load data
df = pd.read_csv("final_dataset.csv")
df["base_date_time"] = pd.to_datetime(df["base_date_time"])
df["date"] = df["base_date_time"].dt.date

# 🔹 Select ship
target_ship = 367047270
ship = df[df["mmsi"] == target_ship]

selected_date = ship["date"].unique()[0]
ship_day = ship[ship["date"] == selected_date].copy()
ship_day = ship_day.sort_values("base_date_time").reset_index(drop=True)


# 🔥 JUMP ATTACK
def apply_jump(df, attack_index, offset=0.01):

    attacked = df.copy()

    for i in range(attack_index, len(attacked)):
        attacked.iloc[i, attacked.columns.get_loc("latitude")] += offset
        attacked.iloc[i, attacked.columns.get_loc("longitude")] += offset

    return attacked


# 🔹 Attack position
attack_index = 120

attacked = apply_jump(ship_day, attack_index)


# 🔹 Plot
plt.figure(figsize=(8,6))

# 🔵 Original
plt.plot(
    ship_day["longitude"],
    ship_day["latitude"],
    color='blue',
    alpha=0.3,
    label="Original Route"
)

# 🔴 Before jump
plt.plot(
    attacked["longitude"][:attack_index],
    attacked["latitude"][:attack_index],
    linestyle='--',
    color='red'
)

# 🔥 BREAK (important for clean jump)
plt.plot([None], [None])

# 🔴 After jump
plt.plot(
    attacked["longitude"][attack_index:],
    attacked["latitude"][attack_index:],
    color='red',
    label="Jumped Route"
)

# 🟢 Jump start
plt.scatter(
    attacked.iloc[attack_index]["longitude"],
    attacked.iloc[attack_index]["latitude"],
    color='green',
    s=80,
    label="Jump Start"
)

plt.title("GPS Jump Attack")
plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.legend()
plt.grid()
plt.show()