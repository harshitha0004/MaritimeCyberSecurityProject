from haversine import haversine
import numpy as np

def extract_features(df):

    df = df.copy()

    df["time_diff"] = df["base_date_time"].diff().dt.total_seconds()

    distances = [0]
    for i in range(1, len(df)):
        p1 = (df.iloc[i-1]["latitude"], df.iloc[i-1]["longitude"])
        p2 = (df.iloc[i]["latitude"], df.iloc[i]["longitude"])
        distances.append(haversine(p1, p2) * 1000)

    df["distance"] = distances

    df["expected_distance"] = df["sog"] * 0.514 * df["time_diff"]
    df["distance_error"] = abs(df["distance"] - df["expected_distance"])

    df["speed_change"] = df["sog"].diff().fillna(0)
    df["heading_change"] = df["cog"].diff().fillna(0)

    df["acceleration"] = df["speed_change"] / df["time_diff"].replace(0, 1)

    df = df.fillna(0)

    return df[[
        "distance",
        "expected_distance",
        "distance_error",
        "speed_change",
        "heading_change",
        "acceleration"
    ]]