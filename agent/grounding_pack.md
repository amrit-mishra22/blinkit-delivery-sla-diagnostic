# Grounding Pack — Blinkit SLA Insight Co-pilot

## Business Objective

Answer the following operational decision question:

"Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?"

The intended audience is the Regional Operations Director.

All analytical evidence relates exclusively to the supplied synthetic Blinkit delivery dataset covering the four-week period from 5 October to 1 November 2026.

The evidence must not be represented as verified real-world Blinkit operational performance.

## Analytical Definitions

- Primary SLA: an order is on time when delivery_min <= 10.
- Strict SLA: an order is on time when delivery_min < 10.
- On-time delivery rate: the percentage of clean orders satisfying the relevant SLA definition.
- Operational cell: a combination of geographical cluster and time band.
- Eligible operational cell: a cluster-band combination containing at least 150 clean orders.
- Morning: order hours 6 to 10.
- Lunch: order hours 11 to 14.
- Afternoon: order hours 15 to 18.
- Evening: order hours 19 to 22.
- Regression outcome: delivery_min, measured in minutes.
- Residual: actual delivery time minus predicted delivery time.
- Flagged residual cluster: a cluster with a mean residual strictly greater than +0.5 minutes.

These definitions follow the prescribed analytical methodology implemented in code/part_a.py, code/part_b.py and code/part_c.py.

## Geographical Context

The cluster-to-city mapping follows the original synthetic data generator, generate_data.py.

| City | Clusters |
|---|---|
| Mumbai | Andheri, Powai, Thane |
| Bengaluru | Koramangala, Whitefield, HSR Layout |

Use these classifications when describing geographical performance.

## Grounding Data

The following numerical and categorical facts are copied from the project's verified analytical outputs.

Treat these values as the authoritative evidence for this assignment. Do not substitute external statistics or industry estimates.

### Data Quality and Baseline Performance

Source: outputs/part_a_results.txt

| Result key | Value |
|---|---|
| `raw_rows` | 9060 |
| `duplicate_rows` | 60 |
| `rows_after_dedupe` | 9000 |
| `blank_delivery_min` | 266 |
| `impossible_delivery` | 23 |
| `impossible_distance` | 42 |
| `distinct_cluster_spellings_before` | 17 |
| `distinct_category_spellings_before` | 10 |
| `distinct_cluster_after` | 6 |
| `distinct_category_after` | 5 |
| `median_valid_delivery` | 9.0000 |
| `median_valid_distance` | 1.8000 |
| `rows_clean` | 8734 |
| `distinct_order_dates` | 28 |
| `orders_mumbai` | 4349 |
| `orders_bengaluru` | 4385 |
| `on_time_pct` | 77.9025 |
| `on_time_pct_strict` | 65.0905 |
| `mean_delivery_min` | 8.7362 |
| `median_delivery_min` | 9.0000 |
| `fruits_veg_orders` | 1891 |
| `evening_peak_orders` | 2757 |

The primary on-time delivery rate is 77.9025%, while the stricter definition produces 65.0905%.

The difference between these definitions is 77.9025 - 65.0905 = 12.8120 percentage points.

The blank delivery-time share after deduplication is (266 / 9000) x 100 = 2.9556%.

These are overall historical reference values for the synthetic dataset, not experimental treatment or control outcomes.

### Operational Bottlenecks and Hypothesis Tests

Source: outputs/part_b_results.txt

| Result key | Value |
|---|---|
| `cells_with_150_or_more` | 24 |
| `bottleneck_1` | Andheri \| Evening |
| `bottleneck_1_on_time_pct` | 8.2627 |
| `bottleneck_2` | Koramangala \| Evening |
| `bottleneck_2_on_time_pct` | 30.5785 |
| `bottleneck_3` | Whitefield \| Lunch |
| `bottleneck_3_on_time_pct` | 51.4986 |
| `fourth_lowest_cell` | Powai \| Evening |
| `fourth_lowest_on_time_pct` | 70.1717 |
| `lowest_band` | Evening |
| `lowest_band_on_time_pct` | 54.2256 |
| `lowest_category` | Fruits & Vegetables |
| `lowest_category_on_time_pct` | 62.8239 |
| `lowest_cluster` | Andheri |
| `lowest_cluster_on_time_pct` | 64.9351 |
| `bottleneck_orders` | 1323 |
| `test1_mean_a` | 8.1374 |
| `test1_mean_b` | 12.0907 |
| `test1_t` | -52.8482 |
| `test1_df` | 1676.2445 |
| `test1_p_one_tail` | 0.0000 |
| `test1_reject_h0` | yes |
| `test2_mean_a` | 8.2602 |
| `test2_mean_b` | 8.3104 |
| `test2_t` | -0.6139 |
| `test2_df` | 2882.7790 |
| `test2_p_one_tail` | 0.2697 |
| `test2_reject_h0` | no |

Test 1 compares the delivery times of orders outside the three bottleneck cells (Sample A) against orders within those cells (Sample B).

At alpha = 0.05, reject H0 in favour of the alternative that remaining orders are faster on average.

The observed mean delivery-time difference is 12.0907 - 8.1374 = 3.9533 minutes.

The three bottleneck cells were selected because they performed poorly in the same dataset used for testing. Consequently, the nominal p-value overstates the strength of independent evidence.

Test 2 compares Thane orders (Sample A) against Powai orders (Sample B).

At alpha = 0.05, fail to reject H0. The available evidence is insufficient to conclude that Thane orders are faster on average than Powai orders.

Failure to reject H0 does not establish equality between the clusters.

### Regression, Intervention Estimates and Residuals

Source: outputs/part_c_results.txt

| Result key | Value |
|---|---|
| `corr_riders_evening_peak` | -0.9607 |
| `corr_items_distance` | -0.0158 |
| `full_model_r2` | 0.6792 |
| `full_model_coef_evening_peak` | 2.7852 |
| `full_model_coef_riders` | 0.2662 |
| `model_n` | 8734 |
| `model_r2` | 0.6790 |
| `coef_intercept` | 2.4396 |
| `p_intercept` | 0.0000 |
| `coef_items` | 0.3472 |
| `p_items` | 0.0000 |
| `coef_distance_km` | 2.0674 |
| `p_distance_km` | 0.0000 |
| `coef_evening_peak` | 2.5454 |
| `p_evening_peak` | 0.0000 |
| `coef_fruits_veg` | 1.5656 |
| `p_fruits_veg` | 0.0000 |
| `fix_rank_1` | shorter_radius_0_5km |
| `fix_rank_1_minutes_saved` | 9028.5037 |
| `fix_rank_2` | evening_peak_capacity |
| `fix_rank_2_minutes_saved` | 7017.7456 |
| `fix_rank_3` | fruits_veg_picking |
| `fix_rank_3_minutes_saved` | 2960.5123 |
| `clusters_flagged_residual_gt_0_5` | Andheri |
| `top_residual_cluster` | Andheri |
| `top_residual_cluster_mean` | 0.9345 |

The full model includes items, distance_km, evening_peak, fruits_veg and riders_per_open_order.

The correlation of -0.9607 between rider availability and evening peak exceeds the prescribed absolute multicollinearity warning threshold of 0.70.

The positive full-model rider coefficient of 0.2662 is counterintuitive and must not be interpreted as evidence that increasing rider availability causes delivery delays.

The final model removes riders_per_open_order and retains the other four predictors.

Each additional kilometre is associated with 2.0674 additional delivery minutes, holding the other included predictors constant.

Evening orders are associated with 2.5454 additional minutes, and fruits-and-vegetables orders are associated with 1.5656 additional minutes, conditional on the remaining predictors.

The final model explains observed delivery-time variation with an R-squared of 0.6790. This is not a measure of guaranteed predictive accuracy.

Andheri's positive mean residual of 0.9345 minutes exceeds the prescribed threshold. Its underlying cause remains unknown.

### Intervention Sizing Methodology

The three intervention estimates use full-precision final-model coefficients and the prescribed formulas:

| Fix | Formula |
|---|---|
| evening_peak_capacity | coef_evening_peak x evening_peak_orders |
| fruits_veg_picking | coef_fruits_veg x fruits_veg_orders |
| shorter_radius_0_5km | coef_distance_km x 0.5 x model_n |

The exact estimated savings are those recorded in outputs/part_c_results.txt.

Do not replace these values with estimates recalculated using rounded coefficients.

All savings represent estimated aggregate delivery minutes over the four-week observation period, not measured financial savings or guaranteed operational improvements.

## Decision Guidelines

- **Bottleneck prioritisation:** Use cluster-band performance rather than cluster averages alone to identify where the delivery promise is breaking. Retain the prescribed minimum cell volume of 150 orders.

- **Statistical significance:** Apply alpha = 0.05 to the prescribed hypothesis tests. Distinguish statistical significance from operational importance and explicitly acknowledge the selection bias affecting Test 1.

- **Model selection:** Use the final four-predictor model for intervention sizing and residual interpretation. Do not interpret the positive rider coefficient in the full model as a reason to reduce rider capacity.

- **Numerical ranking:** Preserve the mathematical ranking by estimated minutes saved: shorter delivery radius first, evening peak capacity second and fruits-and-vegetables picking third.

- **Managerial priority:** Consider the severity and concentration of SLA failures, the scope of each intervention and operational feasibility. The proposed implementation order is evening peak capacity first, shorter delivery radius second and fruits-and-vegetables picking third. This differs from the numerical ranking because evening capacity directly targets the two worst-performing operational cells and may be easier to pilot. Feasibility and costs remain unmeasured.

- **Residual investigation:** Prioritise further investigation of Andheri because its mean residual exceeds the prescribed threshold. Traffic, dispatch delays and picking queues may be considered hypotheses, but the underlying cause is unknown.

- **Experimental validation:** Recommend a randomised store-evening-shift pilot of additional rider capacity in Andheri and Koramangala. Compare treatment and control on-time delivery rates using the inclusive SLA definition, account for shift-level randomisation and apply alpha = 0.05. Treat this as a proposed experiment, not a completed test.

- **Balanced decision-making:** Do not recommend an intervention solely because it has the largest regression coefficient, smallest p-value or highest estimated aggregate savings. Consider service quality, strict SLA performance, median delivery time, missing delivery-time share, rider safety, costs and implementation feasibility.

## Guardrails

- **Evidence grounding:** Use only the supplied evidence. Cite the exact source filename and result key or table entry supporting each material numerical claim. Do not invent missing statistics or claim access to files that have not been supplied.

- **PII protection:** Never paste, upload, reproduce or request personally identifiable customer, rider or employee information in a cloud AI assistant. Any personal information must be removed or anonymised locally before analysis. Use only synthetic, aggregated or appropriately anonymised evidence.

- **Causal integrity:** Distinguish association from causation. Where the available evidence cannot establish an underlying operational cause, explicitly state "cause unknown".

- **Numerical integrity:** Preserve the supplied numerical precision, units and SLA definitions. A displayed p-value of 0.0000 is not proof that the true p-value equals zero. Do not treat estimated aggregate delivery minutes as guaranteed labour or financial savings.

- **Scope restriction:** Do not introduce external company claims, unsupported industry benchmarks, cost estimates or live operational information. Clearly identify the dataset as synthetic. If evidence is unavailable, state that limitation.

- **Human oversight:** All AI-generated conclusions require independent verification against the committed analytical outputs. The assistant may recommend actions but must not implement operational changes, approve expenditure or replace human accountability.

## Accountability

The grounding pack supports evidence-based decision assistance but does not guarantee that every generated response will be correct.

The human analyst is responsible for checking numerical claims, statistical interpretations and recommendations before they are accepted.

Final operational decisions remain with the Regional Operations Director.
