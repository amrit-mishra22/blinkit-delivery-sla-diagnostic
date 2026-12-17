import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


# Define standardised cluster mappings

cluster_mapping = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout"
}


# Define categorical standardisation functions

def standardise_cluster(value):
    return cluster_mapping[value.strip().lower()]


def standardise_category(value):
    return value.strip().lower().replace("and", "&").title()


# Define temporal feature extraction functions

def extract_hour(ts):
    return int(ts[11:13])


def classify_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    elif 19 <= hour <= 22:
        return "Evening"


# Build a reproducible data cleaning and analytical pipeline

def clean_data():

    # Load original order-level data

    df_raw = load_csv("data/orders_raw.csv")
    raw_rows = len(df_raw)

    # Identify and remove exact duplicate observations

    duplicate_rows = int(df_raw.duplicated(keep="first").sum())

    df = drop_exact_duplicates(df_raw).copy()

    rows_after_dedupe = len(df)

    # Assess data quality before corrective transformations

    blank_delivery_min = int(df["delivery_min"].isna().sum())

    impossible_delivery = int((df["delivery_min"] > 90).sum())

    impossible_distance = int((df["distance_km"] > 10).sum())

    distinct_cluster_spellings_before = count_distinct(df["cluster"])

    distinct_category_spellings_before = count_distinct(df["category"])

    # Standardise categorical variables

    df["cluster"] = df["cluster"].map(standardise_cluster)

    df["category"] = df["category"].map(standardise_category)

    distinct_cluster_after = count_distinct(df["cluster"])

    distinct_category_after = count_distinct(df["category"])

    # Calculate valid medians before numerical replacement

    median_valid_delivery = df[
        df["delivery_min"] <= 90
    ]["delivery_min"].median()

    median_valid_distance = df[
        df["distance_km"] <= 10
    ]["distance_km"].median()

    # Correct impossible numerical observations

    df.loc[
        df["delivery_min"] > 90, "delivery_min"
    ] = median_valid_delivery

    df.loc[
        df["distance_km"] > 10, "distance_km"
    ] = median_valid_distance

    # Exclude observations with missing delivery times

    df = df.dropna(subset=["delivery_min"]).copy()

    rows_clean = len(df)

    # Derive temporal analytical variables

    df["order_date"] = pd.to_datetime(
        df["order_ts"]
    ).dt.normalize()

    df["order_hour"] = df["order_ts"].map(extract_hour)

    df["band"] = df["order_hour"].map(classify_band)

    # Derive SLA and operational indicators

    df["on_time"] = (
        df["delivery_min"] <= 10
    ).astype(int)

    df["on_time_strict"] = (
        df["delivery_min"] < 10
    ).astype(int)

    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)

    df["evening_peak"] = (
        df["band"] == "Evening"
    ).astype(int)

    # Calculate temporal coverage and geographical distribution

    distinct_order_dates = count_distinct(df["order_date"])

    orders_mumbai = int((df["city"] == "Mumbai").sum())

    orders_bengaluru = int((df["city"] == "Bengaluru").sum())

    # Calculate baseline delivery performance metrics

    on_time_pct = df["on_time"].mean() * 100

    on_time_pct_strict = df["on_time_strict"].mean() * 100

    mean_delivery_min = df["delivery_min"].mean()

    median_delivery_min = df["delivery_min"].median()

    # Calculate category and peak-hour order volumes

    fruits_veg_orders = int(df["fruits_veg"].sum())

    evening_peak_orders = int(df["evening_peak"].sum())

    # Consolidate analytical results in prescribed order

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": rows_clean,
        "distinct_order_dates": distinct_order_dates,
        "orders_mumbai": orders_mumbai,
        "orders_bengaluru": orders_bengaluru,
        "on_time_pct": on_time_pct,
        "on_time_pct_strict": on_time_pct_strict,
        "mean_delivery_min": mean_delivery_min,
        "median_delivery_min": median_delivery_min,
        "fruits_veg_orders": fruits_veg_orders,
        "evening_peak_orders": evening_peak_orders
    }

    return df, results


# Export analytical results when executed directly

if __name__ == "__main__":

    # Generate the raw dataset fingerprint
    from pathlib import Path
    import pandas as pd

    fingerprint_raw = pd.read_csv("data/orders_raw.csv")

    fingerprint_lines = [
        f"orders_raw.csv rows = {len(fingerprint_raw)}",
        f"sum of items = {int(fingerprint_raw['items'].sum())}",
        f"sum of store_id = {int(fingerprint_raw['store_id'].sum())}"
    ]

    fingerprint_content = "\n".join(fingerprint_lines)
    fingerprint_content += '\n'

    Path("outputs").mkdir(parents=True, exist_ok=True)

    Path("outputs/fingerprint.txt").write_text(
        fingerprint_content,
        encoding="utf-8"
    )

    df, results = clean_data()

    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
