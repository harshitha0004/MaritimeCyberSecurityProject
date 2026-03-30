import joblib

model = joblib.load("model/model.pkl")

def get_anomaly_scores(features):
    scores = model.decision_function(features)
    return scores