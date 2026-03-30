import math
import pandas as pd

def apply_drift(current, i, attack_start_index, base_dx, base_dy):

    drift_strength = 0.0005
    growth = (i - attack_start_index + 1) * drift_strength

    perp_dx = -base_dy
    perp_dy = base_dx

    current["latitude"] += growth * perp_dy
    current["longitude"] += growth * perp_dx

    return current


def apply_jump_sequence(current, i, jump_start):

    jump_offset = 0.08

    # apply jump for 5 consecutive points
    if jump_start <= i < jump_start + 5:
        current["latitude"] += jump_offset
        current["longitude"] += jump_offset

    return current

def apply_replay_attack(df, start_src, start_dest, length):

    attacked = df.copy()

    # extract segment
    segment = df.iloc[start_src:start_src+length][["latitude","longitude"]].values

    # 🔥 REPLACE (NOT INSERT)
    for i in range(length):
        if start_dest + i < len(attacked):
            attacked.iloc[start_dest + i, attacked.columns.get_loc("latitude")] = segment[i][0]
            attacked.iloc[start_dest + i, attacked.columns.get_loc("longitude")] = segment[i][1]

    return attacked