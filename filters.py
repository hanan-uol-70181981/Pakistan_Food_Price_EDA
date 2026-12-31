"""Reusable data loading, cleaning and filtering functions."""
import pandas as pd

DATA_URL = "https://huggingface.co/datasets/junaid008/pak_food_prices/resolve/main/csv/pak_food_prices.csv"

def load_and_clean(path_or_url=DATA_URL):
    df = pd.read_csv(path_or_url)
    df = df.drop_duplicates().copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    numeric = ["year", "month", "latitude_deg", "longitude_deg", "price_pkr", "price_usd"]
    for col in numeric:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["date", "province", "city", "category", "commodity", "unit", "price_pkr"])
    df = df[df["price_pkr"] > 0].copy()
    for col in ["province", "city", "category", "commodity", "unit"]:
        df[col] = df[col].astype("string").str.strip()
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    return df
