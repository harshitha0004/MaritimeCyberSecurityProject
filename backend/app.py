from flask import Flask, request, jsonify
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

df = pd.read_csv("data/dataset.csv")
df["base_date_time"] = pd.to_datetime(df["base_date_time"])

active_session = {
    "ship_id": None,
    "route": [],
    "original_route": [],
    "index": 0,
    "attack": None,
    "logs": [],
    "alert": None
}

@app.route("/ships")
def ships():
    result = {}
    for m in df["mmsi"].unique():
        result[str(int(m))] = df[df["mmsi"] == m]["vessel_name"].iloc[0]
    return jsonify(result)

@app.route("/start", methods=["POST"])
def start():
    global active_session

    ship_id = int(request.json["ship_id"])
    ship = df[df["mmsi"] == ship_id].sort_values("base_date_time")

    route = ship[["latitude","longitude","sog","cog"]].values.tolist()

    active_session = {
        "ship_id": ship_id,
        "route": route.copy(),
        "original_route": route.copy(),
        "index": 0,
        "attack": None,
        "logs": [],
        "alert": None
    }

    return jsonify({"msg":"started"})

@app.route("/state")
def state():
    if active_session["ship_id"] is None:
        return jsonify({"active": False})

    return jsonify({
        "active": True,
        "ship_id": active_session["ship_id"],
        "route": active_session["route"][:active_session["index"]]
    })

@app.route("/inject", methods=["POST"])
def inject():
    global active_session

    attack = request.json["attack"]
    active_session["attack"] = attack
    active_session["logs"].append(f"🚨 {attack.upper()} attack started")

    return jsonify({"msg":"ok"})

@app.route("/end_attack", methods=["POST"])
def end_attack():
    global active_session

    active_session["attack"] = None
    active_session["logs"].append("Attack stopped")

    return jsonify({"msg":"stopped"})

@app.route("/next")
def next_point():
    global active_session

    if active_session["index"] >= len(active_session["route"]) - 1:
        return jsonify({"end": True})

    i = active_session["index"]

    orig = active_session["original_route"][i]
    lat, lon, sog, cog = orig

    if active_session["attack"] == "jump" and i > 10:
        next_pt = active_session["original_route"][i + 1]
        dlat = next_pt[0] - lat
        dlon = next_pt[1] - lon

        lat = lat + 20 * dlat
        lon = lon + 20 * dlon

        active_session["logs"].append(f"Jump at {i}")

    elif active_session["attack"] == "drift" and i > 10:
        drift_strength = 0.0005
        drift = drift_strength * (i - 10)

        lat = lat + drift
        lon = lon + drift

        active_session["logs"].append(f"Drift at {i}")

    elif active_session["attack"] == "dos" and i > 10:
        prev = active_session["route"][i - 1]
        lat, lon = prev[0], prev[1]
        sog = 0

        active_session["logs"].append(f"DoS at {i}")

    elif active_session["attack"] == "replay" and i > 20:
        replay_index = i - 20
        replay_point = active_session["original_route"][replay_index]

        lat, lon, sog, cog = replay_point

        active_session["logs"].append(f"Replay at {i}")

    if i > 0:
        prev = active_session["route"][i - 1]

        dist = ((lat - prev[0])**2 + (lon - prev[1])**2) ** 0.5

        if dist > 0.01 or sog == 0:
            active_session["alert"] = "🚨 GPS Anomaly Detected!"
            active_session["logs"].append(f"Anomaly detected at {i}")
        else:
            active_session["alert"] = None

    active_session["route"][i] = [lat, lon, sog, cog]

    active_session["index"] += 1

    return jsonify({
        "lat": lat,
        "lon": lon,
        "sog": sog,
        "cog": cog,
        "alert": active_session["alert"]
    })

@app.route("/analysis")
def analysis():
    return jsonify({
        "original": active_session["original_route"],
        "attacked": active_session["route"],
        "logs": active_session["logs"]
    })

if __name__ == "__main__":
    app.run(debug=True)