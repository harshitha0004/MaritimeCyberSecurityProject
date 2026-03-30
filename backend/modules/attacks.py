import numpy as np

# 🔥 JUMP ATTACK (realistic)
def apply_jump_realistic(df, attack_start, duration=20, offset=0.02):

    attacked = df.copy()
    attack_end = attack_start + duration

    # Phase 1: jump
    for i in range(attack_start, min(attack_end, len(attacked))):
        attacked.loc[i, "latitude"] += offset
        attacked.loc[i, "longitude"] += offset

    # Phase 2: return
    for i in range(attack_end, min(attack_end + duration, len(attacked))):
        factor = (i - attack_end) / duration
        attacked.loc[i, "latitude"] += offset * (1 - factor)
        attacked.loc[i, "longitude"] += offset * (1 - factor)

    return attacked


# 🔥 DRIFT ATTACK
def apply_drift(df, attack_start, drift=0.001):

    attacked = df.copy()

    for i in range(attack_start, len(attacked)):
        attacked.loc[i, "latitude"] += drift * (i - attack_start)
        attacked.loc[i, "longitude"] += drift * (i - attack_start)

    return attacked


# 🔥 DoS (inconsistent)
def apply_dos(df, attack_start, duration=20):

    attacked = df.copy()

    lat = attacked.loc[attack_start, "latitude"]
    lon = attacked.loc[attack_start, "longitude"]

    for i in range(attack_start, min(attack_start + duration, len(attacked))):
        attacked.loc[i, "latitude"] = lat
        attacked.loc[i, "longitude"] = lon
        attacked.loc[i, "sog"] = 6  # fake movement

    return attacked
def apply_replay(df, attack_start, length=20):

    attacked = df.copy()

    # 🔥 take previous segment
    start_src = max(0, attack_start - length)
    segment = df.iloc[start_src:attack_start][["latitude", "longitude"]].values

    # 🔥 replay it forward
    for i in range(len(segment)):
        if attack_start + i < len(attacked):
            attacked.loc[attack_start + i, "latitude"] = segment[i][0]
            attacked.loc[attack_start + i, "longitude"] = segment[i][1]

    return attacked