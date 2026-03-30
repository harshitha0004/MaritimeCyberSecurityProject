def calculate_risk(anomaly_count, total_points):

    ratio = anomaly_count / total_points

    if ratio < 0.05:
        return 0.2, "LOW"
    elif ratio < 0.15:
        return 0.5, "MEDIUM"
    else:
        return 0.8, "HIGH"