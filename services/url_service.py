import joblib
from utils.feature_extractors import extract_url_features

MODEL_PATH = "ml_models/url_model.pkl"

def predict_url_risk(url: str):
    model = joblib.load(MODEL_PATH)

    features = extract_url_features(url)
    probability = model.predict_proba([features])[0][1]

    if probability < 0.3:
        label = "LOW"
    elif probability < 0.6:
        label = "MEDIUM"
    else:
        label = "HIGH"

    return probability, label
