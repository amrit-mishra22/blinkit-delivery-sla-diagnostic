# Chart Specification — Blinkit Delivery SLA Diagnostic

## Dashboard Objective

The proposed executive dashboard supports the Regional Operations Director in identifying delivery SLA bottlenecks, comparing candidate operational interventions and investigating geographical performance gaps that remain unexplained by the regression model.

All values originate from the reproducible analytical outputs of the synthetic Blinkit delivery dataset covering 5 October to 1 November 2026.

The dashboard is a proposed analytical design rather than a deployed operational monitoring system.

## Chart 1 — Operational SLA Bottlenecks

### Business Question

Where is the 10-minute delivery promise breaking across Mumbai and Bengaluru, and which cluster-band combinations require immediate operational attention?

### Chart Type and Visualisation Rule

Ranked horizontal bar chart.

Visualisation rule: comparison.

Horizontal bars enable accurate comparison of on-time delivery rates across operational cells while accommodating descriptive cluster-band labels.

The bars are sorted by on-time delivery rate in ascending order, placing the worst-performing cells first.

All 24 eligible operational cells are included because they satisfy the prescribed minimum volume of 150 clean orders.

### Axes and Units

- X-axis: on-time delivery rate, expressed as a percentage of clean orders satisfying delivery_min <= 10.
- Y-axis: geographical cluster and time-band combination, a categorical dimension.
- Tooltip: clean order count, expressed in orders, and mean delivery time, expressed in minutes.

### Baseline and Visual Integrity

The horizontal quantitative axis begins at zero and ends at 100%.

A zero baseline ensures that bar lengths remain proportional to the actual on-time delivery rates.

Truncating the axis would exaggerate performance differences and could produce a lie factor greater than 1.

A labelled reference line at the overall on-time delivery rate of 77.9025% provides context for comparing individual operational cells with network-wide performance.

The reference value comes from on_time_pct in outputs/part_a_results.txt.

The reference line is an observed historical baseline, not a management-approved performance target.

### Colour and Accessibility

Use distinct hues to identify the two cities:

- Mumbai: vermilion (#D55E00).
- Bengaluru: blue (#0072B2).

These colours are selected from a colour-blind-friendly palette.

Use consistent saturation across the bars because magnitude is already encoded by bar length.

Do not use rainbow colours or assign arbitrary colours to every operational cell.

City labels, cluster-band labels and direct numerical annotations ensure that interpretation does not depend exclusively on colour.

### Source Data and Values

Source: outputs/part_b_cell_table.csv.

The cell labels are separated into their cluster and band components for presentation.

All order counts, on-time delivery rates and mean delivery times are copied from the committed analytical output.

| Cluster | Band | Orders | On-time delivery rate (%) | Mean delivery time (minutes) |
|---|---|---:|---:|---:|
| Andheri | Evening | 472 | 8.2627 | 13.6377 |
| Koramangala | Evening | 484 | 30.5785 | 11.8079 |
| Whitefield | Lunch | 367 | 51.4986 | 10.4741 |
| Powai | Evening | 466 | 70.1717 | 9.4871 |
| HSR Layout | Evening | 458 | 72.0524 | 9.3166 |
| Thane | Evening | 452 | 73.0088 | 9.2854 |
| Whitefield | Evening | 425 | 75.5294 | 9.1506 |
| HSR Layout | Morning | 306 | 89.5425 | 7.7614 |
| Thane | Morning | 338 | 89.9408 | 7.7751 |
| Thane | Lunch | 379 | 90.2375 | 7.8971 |
| Powai | Afternoon | 278 | 90.2878 | 7.7266 |
| Powai | Lunch | 378 | 90.4762 | 7.7169 |
| Koramangala | Lunch | 397 | 90.9320 | 7.8942 |
| Whitefield | Afternoon | 314 | 91.0828 | 7.7006 |
| HSR Layout | Lunch | 374 | 91.4439 | 7.8824 |
| Whitefield | Morning | 341 | 91.4956 | 7.7801 |
| Thane | Afternoon | 280 | 91.7857 | 7.6821 |
| Andheri | Afternoon | 317 | 91.7981 | 7.6877 |
| HSR Layout | Afternoon | 318 | 91.8239 | 7.7327 |
| Andheri | Morning | 297 | 91.9192 | 7.7576 |
| Andheri | Lunch | 377 | 92.0424 | 7.7772 |
| Powai | Morning | 315 | 92.0635 | 7.7968 |
| Koramangala | Morning | 317 | 92.4290 | 7.6120 |
| Koramangala | Afternoon | 284 | 92.6056 | 7.6268 |

### Intended Decision

Prioritise operational investigation of Andheri Evening, Koramangala Evening and Whitefield Lunch.

The chart identifies where performance deteriorates but cannot establish why those operational cells perform poorly.

Underlying cause: cause unknown.

## Chart 2 — Estimated Operational Intervention Savings

### Business Question

Which candidate operational interventions have the greatest estimated aggregate delivery-time benefit, and how does their mathematical ranking differ from the recommended implementation priority?

### Chart Type and Visualisation Rule

Ranked horizontal bar chart with direct numerical annotations.

Visualisation rule: comparison.

The bars are sorted by estimated aggregate minutes saved in descending order.

The recommended implementation priority is displayed as a separate annotation so that managerial judgement does not distort the mathematical ranking.

### Axes and Units

- X-axis: estimated aggregate delivery minutes saved over the four-week observation period, measured in minutes.
- Y-axis: operational intervention, a categorical dimension.
- Annotation: mathematical rank and recommended implementation priority, expressed as ordinal ranks.

### Baseline and Visual Integrity

The quantitative axis begins at zero.

Bar lengths must remain proportional to the estimated aggregate minutes saved.

A truncated baseline would exaggerate differences between intervention estimates and could produce a lie factor greater than 1.

Do not represent the estimates using three-dimensional bars, proportional-area icons or pictograms whose dimensions could distort relative magnitudes.

The estimates represent conditional model-based scenarios, not realised operational savings.

### Colour and Accessibility

Use a consistent blue hue (#0072B2) for all three intervention bars.

The bar length communicates the estimated magnitude, making a separate saturation scale unnecessary.

Display the recommended implementation priority using direct text annotations rather than red-green colour coding.

Use a colour-blind-friendly palette and avoid rainbow colours.

Maintain equal bar thickness and consistent spacing.

### Source Data and Values

Source: outputs/part_c_results.txt.

The estimated savings and mathematical ranks are copied from the committed analytical results.

The recommended implementation priorities are taken from the evidence-informed recommendation in docs/part_c_findings.md.

| Mathematical rank | Intervention | Estimated aggregate minutes saved | Recommended implementation priority |
|---:|---|---:|---:|
| 1 | shorter_radius_0_5km | 9028.5037 | 2 |
| 2 | evening_peak_capacity | 7017.7456 | 1 |
| 3 | fruits_veg_picking | 2960.5123 | 3 |

The source result keys are fix_rank_1, fix_rank_1_minutes_saved, fix_rank_2, fix_rank_2_minutes_saved, fix_rank_3 and fix_rank_3_minutes_saved.

### Intended Decision

The shorter-radius intervention has the highest mathematical estimate of aggregate minutes saved.

However, evening peak capacity is recommended as the first operational pilot because it directly addresses the two worst-performing operational cells.

The fruits-and-vegetables picking intervention remains the third recommended priority.

Implementation feasibility, costs and causal effects have not been established.

The three estimates must not be added together and presented as guaranteed combined savings.

## Chart 3 — Cluster-Level Residual Diagnostics

### Business Question

In which geographical clusters does the final regression model systematically underpredict or overpredict observed delivery times?

### Chart Type and Visualisation Rule

Diverging horizontal bar chart centred on zero.

Visualisation rule: comparison.

A diverging bar chart communicates both the direction and magnitude of the mean residual for each cluster.

Positive residuals indicate that actual delivery times are higher than predicted delivery times on average.

Negative residuals indicate that actual delivery times are lower than predicted delivery times on average.

Clusters are sorted by mean residual in descending order.

### Axes and Units

- X-axis: mean residual, expressed in delivery minutes.
- Y-axis: geographical cluster, a categorical dimension.
- Diagnostic reference line: +0.5 minutes.

### Baseline and Visual Integrity

Zero is the central baseline because a residual of zero indicates no average difference between actual and predicted delivery time.

Positive bars extend to the right and negative bars extend to the left.

The quantitative axis should use symmetric limits around zero, with equal scaling on both sides.

This prevents one direction of prediction error from appearing disproportionately large.

A labelled reference line at +0.5 minutes identifies the prescribed positive residual threshold.

The flag applies only to mean residuals strictly greater than +0.5 minutes.

The threshold is a diagnostic rule, not a statistical confidence interval or formal significance test.

### Colour and Accessibility

Use a colour-blind-friendly categorical palette:

- Vermilion (#D55E00): positive residual exceeding the diagnostic threshold.
- Blue (#0072B2): positive residual not exceeding the diagnostic threshold.
- Neutral grey (#8B98A5): negative residual.

Hue identifies diagnostic status rather than creating an artificial ranking.

Magnitude is communicated through bar length, so additional saturation encoding is unnecessary.

Direct numerical labels and the zero baseline ensure that the meaning remains clear without colour.

Do not use rainbow colours or rely exclusively on red-green distinctions.

### Source Data and Values

Source: outputs/part_c_residual_by_cluster.csv.

| Cluster | Mean residual (minutes) |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

The flagged cluster is Andheri, as independently recorded by clusters_flagged_residual_gt_0_5 in outputs/part_c_results.txt.

### Intended Decision

Investigate Andheri because the final model underpredicts its delivery times by an average of 0.9345 minutes.

Potential explanations may include operational factors not represented in the final model.

The residual is a diagnostic signal rather than evidence of a confirmed operational cause.

Underlying cause: cause unknown.

## Dashboard Layout and Interaction

Use a tiled dashboard layout with the operational SLA bottleneck chart occupying the largest panel on the left, the intervention savings chart positioned in the upper-right panel and the cluster-level residual chart positioned in the lower-right panel. Display the overall on-time delivery rate of 77.9025% as a contextual KPI above the charts, sourced from outputs/part_a_results.txt. Chart 1 acts as the primary dashboard filter: selecting an operational cell passes its cluster identity to the other charts, while Chart 3 displays the corresponding cluster's previously calculated residual. In a future interactive implementation, Chart 2 would recalculate conditional intervention estimates for the selected cluster using its clean-order count, evening-order count, fruits-and-vegetables-order count and the unchanged full-precision final-model coefficients, rather than incorrectly displaying network-wide savings as local estimates. The reader receives a city filter with All, Mumbai and Bengaluru options and a reset control to restore the network-wide view. The unfiltered chart values are exactly those supplied in the source tables above; filtered intervention estimates would require additional computation and are not represented as existing analytical outputs. A tiled arrangement avoids overlapping charts and preserves consistent reading order from diagnosis to intervention selection and residual investigation.

## Interpretation and Governance

The dashboard communicates descriptive performance, conditional regression-based intervention estimates and residual diagnostics.

It does not establish causal effects or validate the financial feasibility of operational interventions.

All recommendations remain subject to independent human verification, experimental validation and approval by the Regional Operations Director.

The chart specifications and source tables are the submitted deliverable. No rendered chart, dashboard screenshot or external dashboard link is required.
