def calculate_risk(anomaly_count, total_points):
    """
    Calculates risk level based on anomaly rate
    """

    if total_points == 0:
        return "LOW", 0

    rate = anomaly_count / total_points

    if rate < 0.05:
        return "LOW", rate
    elif rate < 0.10:
        return "MEDIUM", rate
    elif rate < 0.20:
        return "HIGH", rate
    else:
        return "CRITICAL", rate