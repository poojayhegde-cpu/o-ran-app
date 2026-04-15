from app.policy.a1_policy import generate_a1_policy

def generate_insights(df):
    results = []

    for _, row in df.iterrows():

        if row["prb_utilization"] > 80 and row["prb_trend"] > 0:
            issue = "High congestion risk"
        elif row["anomaly"] == -1:
            issue = "Anomaly detected"
        else:
            issue = "Normal operation"

        insight = {
            "cell_id": row["cell_id"],
            "issue": issue,
            "prb": row["prb_utilization"]
        }

        # 🧠 A1 POLICY GENERATION
        policy = generate_a1_policy(insight)

        results.append({
            "insight": insight,
            "a1_policy": policy
        })

    return results