import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import welch_test, fmt
from part_a import clean_data


# Aggregate delivery performance across operational dimensions

def aggregate_performance(df, group_column):

    table = df.groupby(group_column).agg(
        orders=("order_id", "size"),
        on_time_pct=("on_time", "mean"),
        mean_delivery_min=("delivery_min", "mean")
    ).reset_index()

    table["on_time_pct"] = table["on_time_pct"] * 100

    table = table.sort_values(
        "on_time_pct",
        ascending=True
    ).reset_index(drop=True)

    return table


# Build a reproducible operational diagnostic pipeline

def analyse_performance():

    # Rebuild the cleaned order-level dataset

    df, _ = clean_data()

    # Construct the combined geographical and temporal dimension

    df["cell"] = df["cluster"] + " | " + df["band"]

    # Aggregate cluster-band performance

    cell_table = aggregate_performance(df, "cell")

    cell_table = cell_table[
        cell_table["orders"] >= 150
    ].reset_index(drop=True)

    cells_with_150_or_more = len(cell_table)

    # Aggregate performance across individual dimensions

    band_table = aggregate_performance(df, "band")

    category_table = aggregate_performance(df, "category")

    cluster_table = aggregate_performance(df, "cluster")

    # Identify the lowest-performing operational cells

    bottleneck_1 = cell_table.iloc[0]["cell"]
    bottleneck_1_on_time_pct = cell_table.iloc[0]["on_time_pct"]

    bottleneck_2 = cell_table.iloc[1]["cell"]
    bottleneck_2_on_time_pct = cell_table.iloc[1]["on_time_pct"]

    bottleneck_3 = cell_table.iloc[2]["cell"]
    bottleneck_3_on_time_pct = cell_table.iloc[2]["on_time_pct"]

    fourth_lowest_cell = cell_table.iloc[3]["cell"]
    fourth_lowest_on_time_pct = cell_table.iloc[3]["on_time_pct"]

    # Identify the lowest-performing individual dimensions

    lowest_band = band_table.iloc[0]["band"]
    lowest_band_on_time_pct = band_table.iloc[0]["on_time_pct"]

    lowest_category = category_table.iloc[0]["category"]
    lowest_category_on_time_pct = category_table.iloc[0]["on_time_pct"]

    lowest_cluster = cluster_table.iloc[0]["cluster"]
    lowest_cluster_on_time_pct = cluster_table.iloc[0]["on_time_pct"]

    # Identify orders exposed to the three bottlenecks

    bottleneck_cells = [
        bottleneck_1,
        bottleneck_2,
        bottleneck_3
    ]

    bottleneck_mask = df["cell"].isin(bottleneck_cells)

    bottleneck_orders = int(bottleneck_mask.sum())

    # Define the statistical significance threshold

    alpha = 0.05

    # Compare remaining orders against bottleneck orders

    test1_a = df.loc[~bottleneck_mask, "delivery_min"]
    test1_b = df.loc[bottleneck_mask, "delivery_min"]

    (
        test1_mean_a,
        test1_mean_b,
        test1_t,
        test1_df,
        test1_p_one_tail
    ) = welch_test(test1_a, test1_b)

    test1_reject_h0 = bool(test1_p_one_tail < alpha)

    # Conduct the geographical control comparison

    test2_a = df.loc[
        df["cluster"] == "Thane",
        "delivery_min"
    ]

    test2_b = df.loc[
        df["cluster"] == "Powai",
        "delivery_min"
    ]

    (
        test2_mean_a,
        test2_mean_b,
        test2_t,
        test2_df,
        test2_p_one_tail
    ) = welch_test(test2_a, test2_b)

    test2_reject_h0 = bool(test2_p_one_tail < alpha)

    # Consolidate analytical results in prescribed order

    results = {
        "cells_with_150_or_more": cells_with_150_or_more,
        "bottleneck_1": bottleneck_1,
        "bottleneck_1_on_time_pct": bottleneck_1_on_time_pct,
        "bottleneck_2": bottleneck_2,
        "bottleneck_2_on_time_pct": bottleneck_2_on_time_pct,
        "bottleneck_3": bottleneck_3,
        "bottleneck_3_on_time_pct": bottleneck_3_on_time_pct,
        "fourth_lowest_cell": fourth_lowest_cell,
        "fourth_lowest_on_time_pct": fourth_lowest_on_time_pct,
        "lowest_band": lowest_band,
        "lowest_band_on_time_pct": lowest_band_on_time_pct,
        "lowest_category": lowest_category,
        "lowest_category_on_time_pct": lowest_category_on_time_pct,
        "lowest_cluster": lowest_cluster,
        "lowest_cluster_on_time_pct": lowest_cluster_on_time_pct,
        "bottleneck_orders": bottleneck_orders,
        "test1_mean_a": test1_mean_a,
        "test1_mean_b": test1_mean_b,
        "test1_t": test1_t,
        "test1_df": test1_df,
        "test1_p_one_tail": test1_p_one_tail,
        "test1_reject_h0": test1_reject_h0,
        "test2_mean_a": test2_mean_a,
        "test2_mean_b": test2_mean_b,
        "test2_t": test2_t,
        "test2_df": test2_df,
        "test2_p_one_tail": test2_p_one_tail,
        "test2_reject_h0": test2_reject_h0
    }

    # Consolidate operational performance tables

    tables = {
        "cell": cell_table,
        "band": band_table,
        "category": category_table,
        "cluster": cluster_table
    }

    return results, tables


# Export analytical results when executed directly

if __name__ == "__main__":

    results, tables = analyse_performance()

    # Write the prescribed statistical results

    with open("outputs/part_b_results.txt", "w") as f:

        for key, value in results.items():

            f.write(f"{key} = {fmt(value)}\n")

    # Export operational performance tables

    for dimension, table in tables.items():

        table.to_csv(
            f"outputs/part_b_{dimension}_table.csv",
            index=False,
            float_format="%.4f"
        )

    # Report analytical results

    for key, value in results.items():

        print(f"{key} = {fmt(value)}")
