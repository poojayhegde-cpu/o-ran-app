import pandas as pd
from sklearn.ensemble import IsolationForest


def load_data(path: str) -> pd.DataFrame:
    """
    Load telemetry CSV file
    """
    return pd.read_csv(path)


def compute_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Simple feature engineering for ORAN rApp
    Adds:
    - prb_trend
    - anomaly
    """

    df = df.copy()

    # Ensure required column exists
    if "prb_utilization" not in df.columns:
        raise ValueError("CSV must contain 'prb_utilization' column")

    # Convert to numeric (safe)
    df["prb_utilization"] = pd.to_numeric(df["prb_utilization"], errors="coerce").fillna(0)

    # -------------------------
    # 1. Trend feature
    # -------------------------
    df["prb_trend"] = df["prb_utilization"].diff().fillna(0)

    # -------------------------
    # 2. Anomaly detection
    # -------------------------
    model = IsolationForest(contamination=0.1, random_state=42)

    df["anomaly"] = model.fit_predict(df[["prb_utilization"]])

    return df