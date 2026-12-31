import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from datetime import date

st.set_page_config(page_title="Pakistan Food Price Explorer", page_icon="📊", layout="wide")
st.title("🇵🇰 From Market to Kitchen")
st.subheader("Pakistan Food Price Trends | 2004–2026")
st.caption("An exploratory analysis of monthly retail prices across five Pakistani cities.")

DATA_URL = "https://huggingface.co/datasets/junaid008/pak_food_prices/resolve/main/csv/pak_food_prices.csv"
DATA_PATH = Path("pak_food_prices_cleaned.csv")
@st.cache_data
def load_data():
    if DATA_PATH.exists():
        df = pd.read_csv(DATA_PATH)
    else:
        df = pd.read_csv(DATA_URL)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in ["year", "month", "latitude_deg", "longitude_deg", "price_pkr", "price_usd"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in ["province", "city", "category", "commodity", "unit"]:
        df[col] = df[col].astype("string").str.strip()
    return df

df_raw = load_data()
required = ["date","year","month","province","city","category","commodity","unit","price_pkr"]
missing_cols = [c for c in required if c not in df_raw.columns]
if missing_cols:
    st.error(f"Dataset is missing required columns: {missing_cols}")
    st.stop()

# Cleaning used for dashboard: invalid dates/prices removed; exact duplicate rows removed.
df = df_raw.drop_duplicates().copy()
df = df.dropna(subset=["date","province","city","category","commodity","unit","price_pkr"])
df = df[df["price_pkr"] > 0].copy()
df["province"] = df["province"].str.title()
df["city"] = df["city"].str.title()
df["category"] = df["category"].str.title()
df["commodity"] = df["commodity"].str.title()
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month

# Sidebar controls
st.sidebar.header("Explore the data")
if st.sidebar.button("↺ Reset all filters"):
    st.rerun()

min_d, max_d = df["date"].min().date(), df["date"].max().date()
date_range = st.sidebar.date_input("Date range", value=(min_d, max_d), min_value=min_d, max_value=max_d)
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_d, max_d

categories = ["All"] + sorted(df["category"].dropna().unique().tolist())
category = st.sidebar.selectbox("Category", categories)
category_df = df if category == "All" else df[df["category"] == category]
commodities = sorted(category_df["commodity"].dropna().unique().tolist())
if not commodities:
    st.warning("No commodities match this category.")
    st.stop()
commodity = st.sidebar.selectbox("Commodity (choose one for fair price comparisons)", commodities)
cities = sorted(df["city"].dropna().unique().tolist())
selected_cities = st.sidebar.multiselect("Cities (multi-select)", cities, default=cities)
provinces = sorted(df["province"].dropna().unique().tolist())
selected_provinces = st.sidebar.multiselect("Provinces (multi-select)", provinces, default=provinces)
search_text = st.sidebar.text_input("Search commodity / city / province", "")
comm_df = df[df["commodity"] == commodity]
if len(comm_df):
    pmin, pmax = float(comm_df["price_pkr"].min()), float(comm_df["price_pkr"].max())
else:
    pmin, pmax = float(df["price_pkr"].min()), float(df["price_pkr"].max())
price_range = st.sidebar.slider("Price range (PKR per unit)", min_value=pmin, max_value=pmax, value=(pmin,pmax))

filtered = df[
    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date) &
    (df["commodity"] == commodity) &
    (df["city"].isin(selected_cities)) &
    (df["province"].isin(selected_provinces)) &
    (df["price_pkr"].between(price_range[0], price_range[1]))
].copy()
if search_text.strip():
    mask = (
        filtered["commodity"].str.contains(search_text, case=False, na=False) |
        filtered["city"].str.contains(search_text, case=False, na=False) |
        filtered["province"].str.contains(search_text, case=False, na=False)
    )
    filtered = filtered[mask]

sns.set_theme(style="whitegrid", palette="crest")
st.markdown(f"### Current view: {commodity} ({filtered['unit'].dropna().iloc[0] if not filtered.empty else 'unit'})")
c1,c2,c3,c4 = st.columns(4)
c1.metric("Records in view", f"{len(filtered):,}")
c2.metric("Average price", f"PKR {filtered['price_pkr'].mean():,.2f}" if not filtered.empty else "—")
c3.metric("Highest price", f"PKR {filtered['price_pkr'].max():,.2f}" if not filtered.empty else "—")
c4.metric("Lowest price", f"PKR {filtered['price_pkr'].min():,.2f}" if not filtered.empty else "—")

if filtered.empty:
    st.warning("No rows match the selected filters. Widen the date, city or price range.")
    st.stop()

# Charts all use the same filtered dataframe.
st.markdown("## Required visualizations")
left,right = st.columns(2)

with left:
    fig, ax = plt.subplots(figsize=(7,4))
    pie_data = filtered["province"].value_counts()
    ax.pie(pie_data, labels=pie_data.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("1. Observation Share by Province")
    st.pyplot(fig); plt.close(fig)

with right:
    fig, ax = plt.subplots(figsize=(7,4))
    sns.histplot(data=filtered, x="price_pkr", bins=25, kde=True, ax=ax)
    ax.set(title="2. Price Distribution", xlabel=f"Price (PKR per {filtered['unit'].iloc[0]})", ylabel="Frequency")
    st.pyplot(fig); plt.close(fig)

left,right = st.columns(2)
monthly = filtered.groupby("date", as_index=False)["price_pkr"].mean().sort_values("date")
with left:
    fig, ax = plt.subplots(figsize=(7,4))
    sns.lineplot(data=monthly, x="date", y="price_pkr", marker="o", ax=ax)
    ax.set(title="3. Monthly Price Trend", xlabel="Date", ylabel="Average price (PKR)")
    ax.tick_params(axis="x", rotation=30)
    st.pyplot(fig); plt.close(fig)
with right:
    city_avg = filtered.groupby("city", as_index=False)["price_pkr"].mean().sort_values("price_pkr", ascending=False)
    fig, ax = plt.subplots(figsize=(7,4))
    sns.barplot(data=city_avg, x="city", y="price_pkr", ax=ax)
    ax.set(title="4. Average Price by City", xlabel="City", ylabel="Average price (PKR)")
    ax.tick_params(axis="x", rotation=25)
    st.pyplot(fig); plt.close(fig)

left,right = st.columns(2)
with left:
    fig, ax = plt.subplots(figsize=(7,4))
    sns.scatterplot(data=filtered, x="year", y="price_pkr", hue="city", alpha=.65, ax=ax)
    ax.set(xlabel="Year", ylabel="Price (PKR)")
    ax.set_title("5. Relationship Between Year and Price")
    st.pyplot(fig); plt.close(fig)
with right:
    fig, ax = plt.subplots(figsize=(7,4))
    sns.boxplot(data=filtered, x="city", y="price_pkr", ax=ax)
    ax.set(title="6. Price Spread and Outliers by City", xlabel="City", ylabel="Price (PKR)")
    ax.tick_params(axis="x", rotation=25)
    st.pyplot(fig); plt.close(fig)

left,right = st.columns(2)
with left:
    pivot = filtered.pivot_table(index="city", columns="year", values="price_pkr", aggfunc="mean")
    fig, ax = plt.subplots(figsize=(7,4))
    if not pivot.empty:
        sns.heatmap(pivot, cmap="YlGnBu", ax=ax)
    ax.set_title("7. Heatmap: City vs Year Average Price")
    st.pyplot(fig); plt.close(fig)
with right:
    area = monthly.copy()
    fig, ax = plt.subplots(figsize=(7,4))
    ax.fill_between(area["date"], area["price_pkr"], alpha=.35)
    ax.plot(area["date"], area["price_pkr"])
    ax.set(title="8. Area Chart: Price Movement Over Time", xlabel="Date", ylabel="Average price (PKR)")
    ax.tick_params(axis="x", rotation=30)
    st.pyplot(fig); plt.close(fig)

left,right = st.columns(2)
with left:
    fig, ax = plt.subplots(figsize=(7,4))
    sns.countplot(data=filtered, x="city", order=filtered["city"].value_counts().index, ax=ax)
    ax.set(title="9. Number of Observations by City", xlabel="City", ylabel="Count")
    ax.tick_params(axis="x", rotation=25)
    st.pyplot(fig); plt.close(fig)
with right:
    fig, ax = plt.subplots(figsize=(7,4))
    sns.violinplot(data=filtered, x="city", y="price_pkr", inner="quartile", ax=ax)
    ax.set(title="10. Violin Plot: Price Distribution by City", xlabel="City", ylabel="Price (PKR)")
    ax.tick_params(axis="x", rotation=25)
    st.pyplot(fig); plt.close(fig)

st.markdown("## Data preview")
st.dataframe(filtered.sort_values("date", ascending=False), use_container_width=True)
st.download_button("Download filtered data (CSV)", filtered.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_pakistan_food_prices.csv", mime="text/csv")
st.caption("Note: Compare prices only within the selected commodity because units differ between commodities. Dataset values are published/modelled estimates and may be revised by the source.")
