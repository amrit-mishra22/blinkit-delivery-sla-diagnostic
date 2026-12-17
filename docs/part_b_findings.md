# Delivery SLA Diagnostic — Part B Findings

## Bottleneck Patterns

The cluster-band analysis identifies Andheri | Evening, Koramangala | Evening and Whitefield | Lunch as the three lowest-performing operational cells, with on-time delivery rates of 8.2627%, 30.5785% and 51.4986%, respectively.

The fourth-lowest cell, Powai | Evening, records an on-time delivery rate of 70.1717%. Its performance exceeds Andheri | Evening by 61.9090 percentage points (70.1717 - 8.2627), Koramangala | Evening by 39.5932 percentage points (70.1717 - 30.5785), and Whitefield | Lunch by 18.6731 percentage points (70.1717 - 51.4986), using the reported rounded values.

The three bottleneck cells collectively account for 1323 cleaned orders, representing approximately 15.1477% of the cleaned dataset (1323 / 8734 × 100). Their concentration within specific geographical and temporal combinations provides a focused starting point for operational investigation.

Sources: outputs/part_b_results.txt, outputs/part_b_cell_table.csv and outputs/part_a_results.txt.

## Operational Performance Across Dimensions

Evening is the lowest-performing time band, with an on-time delivery rate of 54.2256%. Fruits & Vegetables is the lowest-performing product category at 62.8239%, while Andheri is the lowest-performing geographical cluster at 64.9351%.

A cluster-level average alone would conceal important differences across operating periods. For example, Andheri's overall on-time delivery rate of 64.9351% masks its evening performance of 8.2627%, a difference of 56.6724 percentage points (64.9351 - 8.2627). In contrast, Andheri | Lunch achieves 92.0424%.

The combined cluster-band analysis therefore identifies specific operating periods requiring investigation rather than treating an entire geographical cluster as uniformly underperforming.

Sources: outputs/part_b_results.txt, outputs/part_b_band_table.csv, outputs/part_b_category_table.csv, outputs/part_b_cluster_table.csv and outputs/part_b_cell_table.csv.

## SLA Definition and Boundary Sensitivity

The primary on-time delivery rate (on_time_pct), defined as delivery_min <= 10, is 77.9025%. Under the stricter definition (on_time_pct_strict), where delivery_min < 10, the rate declines to 65.0905%.

The difference is 12.8120 percentage points (77.9025 - 65.0905), arising from the treatment of orders delivered at exactly 10 minutes.

The phrase "within 10 minutes" must therefore be explicitly defined as either <= 10 or < 10. Without a consistent boundary definition, reported SLA performance can change even when actual delivery times remain unchanged. The inclusive definition is retained as the primary KPI, while the strict definition serves as a guardrail.

Source: outputs/part_a_results.txt.

## Hypothesis Test 1 — Bottleneck Orders Versus Remaining Orders

The first one-tailed Welch t-test compares the mean delivery time of orders outside the three bottleneck cells (Sample A) against orders within those cells (Sample B).

The null hypothesis (H0) states that mean(A) >= mean(B), meaning that remaining orders are not faster on average than bottleneck orders. The alternative hypothesis (H1) states that mean(A) < mean(B), meaning that remaining orders are faster on average.

The significance level is alpha = 0.05.

The mean delivery time of Sample A is 8.1374 minutes, compared with 12.0907 minutes for Sample B. The observed difference is 3.9533 minutes (12.0907 - 8.1374).

The Welch t-statistic is -52.8482, with 1676.2445 degrees of freedom. The one-tailed p-value is reported as 0.0000 at four-decimal precision. Since the underlying p-value is below alpha = 0.05, H0 is rejected.

The observed results support the alternative hypothesis under the assumptions of the test. However, a displayed p-value of 0.0000 does not imply that the true p-value is exactly zero.

A Type I error would occur if operations concluded that remaining orders were genuinely faster when no such population-level advantage existed. This could lead to unnecessary allocation of resources to the identified bottleneck cells.

The p-value overstates the strength of the evidence because the three bottleneck cells were selected for their poor observed performance in the same dataset used for hypothesis testing, rather than being specified independently before observing the results.

Source: outputs/part_b_results.txt.

## Hypothesis Test 2 — Thane Versus Powai

The second one-tailed Welch t-test compares the mean delivery time of Thane orders (Sample A) against Powai orders (Sample B).

The null hypothesis (H0) states that mean(A) >= mean(B), meaning that Thane orders are not faster on average than Powai orders. The alternative hypothesis (H1) states that mean(A) < mean(B), meaning that Thane orders are faster on average.

The significance level is alpha = 0.05.

Thane records a mean delivery time of 8.2602 minutes, while Powai records 8.3104 minutes. The observed difference is 0.0502 minutes (8.3104 - 8.2602).

The Welch t-statistic is -0.6139, with 2882.7790 degrees of freedom. The one-tailed p-value is 0.2697. Since the p-value exceeds alpha = 0.05, H0 is not rejected.

The available evidence is insufficient to conclude that Thane orders are faster on average than Powai orders. Failing to reject H0 does not establish that the two clusters have equal population mean delivery times.

A Type II error would occur if Thane genuinely had a lower population mean delivery time but the test failed to detect that advantage. Operations could consequently overlook a potentially more efficient process worthy of further investigation.

Source: outputs/part_b_results.txt.

## Correlation, Causation and Operational Limitations

The cell-level patterns identify where the delivery promise breaks but not why, because the observed associations establish correlation rather than causation; local traffic congestion is one possible lurking variable that could influence delivery times across geographical clusters and operating periods.

The underlying cause of the identified bottlenecks remains unknown. The findings should guide further investigation rather than be interpreted as proof that a specific operational intervention will improve delivery performance.

Part C will extend this descriptive and inferential analysis through multivariable regression, intervention sizing and residual analysis.

All findings relate exclusively to the supplied synthetic dataset and should not be interpreted as verified evidence of Blinkit's actual operational performance.
