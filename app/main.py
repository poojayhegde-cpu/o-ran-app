from features.feature_engineering import load_data, compute_features
from models.anomaly import detect_anomalies
from agent.agent import generate_insights

def run_rapp():
    df = load_data("../data/telemetry.csv")

    df = compute_features(df)
    df = detect_anomalies(df)

    insights = generate_insights(df)

    for i in insights:
        print(i)

if __name__ == "__main__":
    run_rapp()