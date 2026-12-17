import sys
sys.path.insert(0, ".")

import os
import pandas as pd
import numpy as np

from helpers import ols_report, fmt
from part_a import clean_data


# Build a reproducible regression and operational diagnostic pipeline
def analyse_delivery_drivers():

    # Rebuild the cleaned order-level dataset
    df, part_a_results = clean_data()

    # Define the outcome and candidate predictors
    predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg",
        "riders_per_open_order"
    ]

    y = df["delivery_min"]

    # Assess correlation and potential multicollinearity
    correlation_matrix = df[predictors].corr()

    corr_riders_evening_peak = correlation_matrix.loc[
        "riders_per_open_order", "evening_peak"
    ]

    corr_items_distance = correlation_matrix.loc[
        "items", "distance_km"
    ]

    # Estimate the full regression model
    full_model_table, full_model_r2, full_model_n = ols_report(
        df[predictors],
        y
    )

    full_model_coef_evening_peak = full_model_table.loc[
        "evening_peak", "coef"
    ]

    full_model_coef_riders = full_model_table.loc[
        "riders_per_open_order", "coef"
    ]

    # Exclude rider availability from the final model
    final_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg"
    ]

    # Estimate the final regression model
    final_model_table, model_r2, model_n = ols_report(
        df[final_predictors],
        y
    )

    # Extract full-precision regression coefficients
    coef_intercept = final_model_table.loc[
        "intercept", "coef"
    ]

    coef_items = final_model_table.loc[
        "items", "coef"
    ]

    coef_distance_km = final_model_table.loc[
        "distance_km", "coef"
    ]

    coef_evening_peak = final_model_table.loc[
        "evening_peak", "coef"
    ]

    coef_fruits_veg = final_model_table.loc[
        "fruits_veg", "coef"
    ]

    # Extract coefficient significance results
    p_intercept = final_model_table.loc[
        "intercept", "p_value"
    ]

    p_items = final_model_table.loc[
        "items", "p_value"
    ]

    p_distance_km = final_model_table.loc[
        "distance_km", "p_value"
    ]

    p_evening_peak = final_model_table.loc[
        "evening_peak", "p_value"
    ]

    p_fruits_veg = final_model_table.loc[
        "fruits_veg", "p_value"
    ]

    # Retrieve affected order volumes from Part A
    evening_peak_orders = part_a_results[
        "evening_peak_orders"
    ]

    fruits_veg_orders = part_a_results[
        "fruits_veg_orders"
    ]

    # Estimate aggregate savings from operational interventions
    fix_savings = {
        "evening_peak_capacity": (
            coef_evening_peak * evening_peak_orders
        ),
        "fruits_veg_picking": (
            coef_fruits_veg * fruits_veg_orders
        ),
        "shorter_radius_0_5km": (
            coef_distance_km * 0.5 * model_n
        )
    }

    # Rank operational fixes by estimated minutes saved
    ranked_fixes = sorted(
        fix_savings.items(),
        key=lambda item: item[1],
        reverse=True
    )

    fix_rank_1, fix_rank_1_minutes_saved = ranked_fixes[0]

    fix_rank_2, fix_rank_2_minutes_saved = ranked_fixes[1]

    fix_rank_3, fix_rank_3_minutes_saved = ranked_fixes[2]

    # Define the final model prediction function
    def predict_delivery_time(row):
        return (
            coef_intercept
            + coef_items * row["items"]
            + coef_distance_km * row["distance_km"]
            + coef_evening_peak * row["evening_peak"]
            + coef_fruits_veg * row["fruits_veg"]
        )

    # Calculate order-level predictions and residuals
    df = df.copy()

    df["prediction"] = df.apply(
        predict_delivery_time,
        axis=1
    )

    df["residual"] = (
        df["delivery_min"] - df["prediction"]
    )

    # Aggregate unexplained delivery time by cluster
    residual_by_cluster = (
        df.groupby("cluster")["residual"]
        .mean()
        .reset_index()
        .sort_values(
            by="residual",
            ascending=False
        )
        .reset_index(drop=True)
    )

    # Identify clusters exceeding the prescribed residual threshold
    flagged_clusters = sorted(
        residual_by_cluster.loc[
            residual_by_cluster["residual"] > 0.5,
            "cluster"
        ].tolist()
    )

    clusters_flagged_residual_gt_0_5 = (
        "; ".join(flagged_clusters)
        if flagged_clusters
        else "none"
    )

    top_residual_cluster = residual_by_cluster.loc[
        0, "cluster"
    ]

    top_residual_cluster_mean = residual_by_cluster.loc[
        0, "residual"
    ]

    # Prepare the final regression table in prescribed order
    regression_table = final_model_table.loc[
        ["intercept"] + final_predictors,
        ["coef", "std_err", "t", "p_value"]
    ].copy()

    regression_table.index.name = "term"

    regression_table = regression_table.reset_index()

    # Consolidate results in the prescribed submission order
    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,
        "full_model_r2": full_model_r2,
        "full_model_coef_evening_peak": full_model_coef_evening_peak,
        "full_model_coef_riders": full_model_coef_riders,
        "model_n": model_n,
        "model_r2": model_r2,
        "coef_intercept": coef_intercept,
        "p_intercept": p_intercept,
        "coef_items": coef_items,
        "p_items": p_items,
        "coef_distance_km": coef_distance_km,
        "p_distance_km": p_distance_km,
        "coef_evening_peak": coef_evening_peak,
        "p_evening_peak": p_evening_peak,
        "coef_fruits_veg": coef_fruits_veg,
        "p_fruits_veg": p_fruits_veg,
        "fix_rank_1": fix_rank_1,
        "fix_rank_1_minutes_saved": fix_rank_1_minutes_saved,
        "fix_rank_2": fix_rank_2,
        "fix_rank_2_minutes_saved": fix_rank_2_minutes_saved,
        "fix_rank_3": fix_rank_3,
        "fix_rank_3_minutes_saved": fix_rank_3_minutes_saved,
        "clusters_flagged_residual_gt_0_5": clusters_flagged_residual_gt_0_5,
        "top_residual_cluster": top_residual_cluster,
        "top_residual_cluster_mean": top_residual_cluster_mean
    }

    # Validate analytical completeness and internal consistency
    assert full_model_n == model_n == len(df)

    assert evening_peak_orders == int(
        df["evening_peak"].sum()
    )

    assert fruits_veg_orders == int(
        df["fruits_veg"].sum()
    )

    assert np.isfinite(df["prediction"]).all()

    assert np.isfinite(df["residual"]).all()

    assert abs(df["residual"].mean()) < 1e-8

    assert len(results) == 26

    assert regression_table.shape == (5, 5)

    assert list(regression_table.columns) == [
        "term", "coef", "std_err", "t", "p_value"
    ]

    assert list(regression_table["term"]) == (
        ["intercept"] + final_predictors
    )

    assert len(residual_by_cluster) == df["cluster"].nunique()

    assert list(residual_by_cluster.columns) == [
        "cluster", "residual"
    ]

    assert residual_by_cluster[
        "residual"
    ].is_monotonic_decreasing

    return results, regression_table, residual_by_cluster


# Export analytical results when executed directly
if __name__ == "__main__":

    os.makedirs("outputs", exist_ok=True)

    results, regression_table, residual_by_cluster = (
        analyse_delivery_drivers()
    )

    # Export prescribed numerical results
    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    # Export final regression coefficients and statistical results
    regression_table.to_csv(
        "outputs/part_c_regression.csv",
        index=False,
        float_format="%.4f"
    )

    # Export geographical residual diagnostics
    residual_by_cluster.to_csv(
        "outputs/part_c_residual_by_cluster.csv",
        index=False,
        float_format="%.4f"
    )

    # Report prescribed numerical results
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
