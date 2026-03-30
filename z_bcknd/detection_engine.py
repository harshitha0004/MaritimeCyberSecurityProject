import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371000

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)

    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def detect_anomaly(prev, curr, original):

    # 🔹 Time difference (seconds)
    time_diff = (curr["base_date_time"] - prev["base_date_time"]).total_seconds()
    if time_diff <= 0:
        time_diff = 1

    # 🔹 Actual distance
    distance = haversine(
        prev["latitude"], prev["longitude"],
        curr["latitude"], curr["longitude"]
    )

    # 🔹 Expected distance
    expected = curr["sog"] * 0.514 * time_diff

    # 🔥 Speed violation (for jump)
    speed_score = 1 if distance > expected * 3 else 0

    # 🔹 Heading
    heading_diff = abs(curr["cog"] - prev["cog"])
    heading_score = 1 if heading_diff > 40 else 0

    # 🔹 Path deviation (for drift)
    deviation = haversine(
        original["latitude"], original["longitude"],
        curr["latitude"], curr["longitude"]
    )
    path_score = 1 if deviation > 80 else 0

    return (speed_score, heading_score, path_score)