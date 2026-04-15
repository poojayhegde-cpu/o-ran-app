from fastapi import FastAPI
from app.features.feature_engineering import load_data, compute_features
from app.agent.agent import generate_insights

app = FastAPI()


@app.get("/analyze")
def analyze():
    df = load_data("data/telemetry.csv")

    # 🔥 THIS LINE IS MISSING IN YOUR CURRENT CODE
    df = compute_features(df)

    insights = generate_insights(df)

    return {
        "rows": len(df),
        "insights": insights
    }