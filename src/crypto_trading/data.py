"""Synthetic data generator for paper-only system."""
import pandas as pd
import numpy as np

def generate_synthetic_data(n: int = 200, asset_class: str = "major") -> pd.DataFrame:
    np.random.seed(42)
    dates = pd.date_range("2024-01-01", periods=n, freq="h")
    price = 100 * np.exp(np.cumsum(np.random.normal(0, 0.02 if asset_class != "stable" else 0.001, n)))
    high = price * (1 + np.abs(np.random.normal(0, 0.01, n)))
    low = price * (1 - np.abs(np.random.normal(0, 0.01, n)))
    volume = np.random.lognormal(10, 1, n)
    df = pd.DataFrame({
        "timestamp": dates,
        "open": price,
        "high": high,
        "low": low,
        "close": price,
        "volume": volume
    })
    return df
