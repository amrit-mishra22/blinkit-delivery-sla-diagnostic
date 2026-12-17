# Part C - Delivery Drivers and Operational Recommendations

**Prepared for:** Regional Operations Director

**Scope:** Synthetic Blinkit delivery data covering Mumbai and Bengaluru.

## Executive Assessment

The analysis of 8734 clean orders establishes an overall on-time delivery rate of 77.9025% and a mean delivery time of 8.7362 minutes. The final regression model explains a substantial proportion of observed delivery-time variation, with an R-squared of 0.6790.

The operational evidence supports targeted intervention in evening capacity, delivery distance and fruits-and-vegetables picking. However, the regression estimates represent conditional associations rather than established causal effects.

## Operational Recommendations and Priority

The mathematical ranking based on estimated aggregate minutes saved across the four-week observation period is:

| Numerical rank | Operational fix | Estimated minutes saved |
|---|---|---:|
| 1 | shorter_radius_0_5km | 9028.5037 |
| 2 | evening_peak_capacity | 7017.7456 |
| 3 | fruits_veg_picking | 2960.5123 |

The recommended implementation priority differs from this numerical ranking because operational urgency, implementation feasibility and the concentration of SLA failures should also inform managerial decisions.

### Priority 1: Strengthen Evening Peak Capacity

**Fix:** evening_peak_capacity

**Estimated minutes saved:** 7017.7456

**Proposed owner:** Workforce Planning Manager

Evening is the lowest-performing time band, with an on-time delivery rate of 54.2256%. The two most severe bottlenecks are Andheri during Evening at 8.2627% and Koramangala during Evening at 30.5785%.

The final regression coefficient for evening_peak is 2.5454 minutes, indicating that evening orders are associated with longer delivery times after controlling for the other included predictors.

The prescribed savings scenario applies the full-precision evening peak coefficient to the 2757 evening orders. This produces an estimated aggregate saving of 7017.7456 minutes.

Operations should pilot additional rider capacity and improved shift scheduling during evening demand peaks, initially targeting Andheri and Koramangala.

This intervention is recommended ahead of the shorter-radius scenario despite its lower estimated aggregate saving because it directly addresses the two most severe observed SLA bottlenecks and may be easier to pilot through scheduling changes. Actual staffing costs and implementation feasibility remain unmeasured.

### Priority 2: Reduce Average Delivery Distance

**Fix:** shorter_radius_0_5km

**Estimated minutes saved:** 9028.5037

**Proposed owner:** Last-Mile Network Planning Manager

The final regression coefficient for distance_km is 2.0674 minutes per additional kilometre, holding the other included predictors constant.

The prescribed scenario assumes a reduction of 0.5 km in average delivery distance across the 8734 model observations. Applying the full-precision distance coefficient produces an estimated aggregate saving of 9028.5037 minutes.

This intervention has the highest mathematical savings estimate and potentially addresses delivery delays across all clusters, including the three identified bottleneck cells.

Operations should evaluate nearest-store allocation, delivery catchment boundaries and inventory availability before implementing shorter delivery radii.

The intervention is placed second in the recommended implementation sequence because changes to store allocation and catchment coverage may involve broader operational dependencies than a targeted staffing pilot.

The scenario assumes that the average distance reduction is achievable. The analysis does not establish that longer distances specifically caused the identified bottleneck patterns.

### Priority 3: Improve Fruits-and-Vegetables Picking

**Fix:** fruits_veg_picking

**Estimated minutes saved:** 2960.5123

**Proposed owner:** Dark Store Fulfilment Manager

Fruits & Vegetables is the lowest-performing product category, with an on-time delivery rate of 62.8239%.

The final regression coefficient for fruits_veg is 1.5656 minutes, indicating that orders in this category are associated with longer delivery times than other categories, conditional on the remaining predictors.

The prescribed scenario applies the full-precision fruits-and-vegetables coefficient to the 1891 orders in this category, producing an estimated aggregate saving of 2960.5123 minutes.

Operations should investigate picking layouts, product accessibility, quality inspection and packing workflows to identify opportunities for process improvement.

Whitefield during Lunch has an on-time delivery rate of 51.4986% and warrants further investigation. However, the available results do not establish that fruits-and-vegetables picking is responsible for this specific cluster-band bottleneck.

### Interpretation of Estimated Savings

The savings estimates are model-based scenarios calculated using the formulas prescribed in the assignment and full-precision regression coefficients.

They are aggregate delivery minutes across orders, not directly measured labour savings, financial savings or guaranteed improvements in the on-time delivery rate.

The scenarios assume that the relevant delivery-time penalties can be reduced as specified while other conditions remain unchanged.

The estimates should not be added together and presented as a guaranteed combined benefit because operational interventions may interact and affect overlapping orders.

## Full Model versus Final Model

The Pearson correlation between riders_per_open_order and evening_peak is -0.9607. Its absolute magnitude exceeds the prescribed multicollinearity threshold of 0.70, indicating substantial overlap between these predictors.

In contrast, the correlation between items and distance_km is -0.0158, indicating little linear association between those two predictors.

The full regression model produces an R-squared of 0.6792, an evening_peak coefficient of 2.7852 and a riders_per_open_order coefficient of 0.2662.

The positive rider availability coefficient is counterintuitive because greater rider availability might ordinarily be expected to reduce delivery delays. However, the coefficient should not be interpreted as evidence that increasing rider availability causes slower deliveries.

The strong negative correlation between rider availability and evening demand makes it difficult for the full model to distinguish their separate associations. Multicollinearity can inflate standard errors, destabilise coefficient estimates and produce misleading coefficient signs.

Dropping riders_per_open_order is reasonable because the ratio responds to demand conditions and substantially duplicates the information captured by evening_peak. Evening peak is also a more interpretable condition for operational capacity planning.

The final model retains items, distance_km, evening_peak and fruits_veg.

| Model | R-squared |
|---|---:|
| Full model | 0.6792 |
| Final model | 0.6790 |

Using the reported rounded values, the difference in R-squared is approximately 0.6792 - 0.6790 = 0.0002.

The final model therefore retains nearly all the explanatory power of the full model while removing the strongly overlapping predictor.

## Final Regression Interpretation

The final model is estimated using 8734 observations.

| Predictor | Coefficient | Reported p-value | Conditional interpretation |
|---|---:|---:|---|
| intercept | 2.4396 | 0.0000 | Estimated baseline when all predictors equal zero; not necessarily a realistic order. |
| items | 0.3472 | 0.0000 | Each additional item is associated with 0.3472 additional delivery minutes. |
| distance_km | 2.0674 | 0.0000 | Each additional kilometre is associated with 2.0674 additional delivery minutes. |
| evening_peak | 2.5454 | 0.0000 | Evening orders are associated with 2.5454 additional delivery minutes. |
| fruits_veg | 1.5656 | 0.0000 | Fruits-and-vegetables orders are associated with 1.5656 additional delivery minutes. |

Each interpretation holds the remaining included predictors constant.

All four predictors are statistically significant at alpha = 0.05 under the model's inferential assumptions. The reported p-values of 0.0000 reflect numerical reporting precision and should not be interpreted as mathematically exact zero probabilities.

The final-model evening_peak standard error is 0.0345 minutes, as recorded in outputs/part_c_regression.csv under the evening_peak term and std_err column. Removing the overlapping rider availability variable addresses the identified multicollinearity concern and improves the interpretability of the evening peak coefficient.

The final model's R-squared of 0.6790 measures in-sample explanatory performance. It does not establish out-of-sample predictive accuracy or causal validity.

## Cluster-Level Residual Analysis

Residuals are calculated as actual delivery time minus predicted delivery time using the final regression model.

| Cluster | Mean residual in minutes |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

Andheri is the only cluster whose mean residual exceeds the prescribed threshold of +0.5000 minutes.

Its mean residual of +0.9345 minutes indicates that actual delivery times are systematically longer than predicted on average, even after accounting for order size, distance, evening peak and fruits-and-vegetables orders.

This finding reinforces the Part B evidence that Andheri has the lowest cluster-level on-time delivery rate of 64.9351% and the most severe cluster-band bottleneck during Evening.

The residual does not identify the underlying cause. Potential lurking variables include local traffic congestion, store-level dispatch inefficiencies, picking queues and differences in rider allocation.

The underlying cause is unknown and requires additional operational data and investigation.

The residual threshold is a diagnostic flag for investigation rather than a formal statistical significance test.

## Randomised A/B Experiment

### Objective

Test whether increasing evening rider capacity improves the on-time delivery rate in the identified evening bottlenecks.

### Intervention and Randomisation

Conduct a randomised controlled operational pilot in Andheri and Koramangala during evening operating periods.

Randomise eligible store-evening shifts rather than individual orders because riders and dispatch capacity are shared across orders within a shift.

Use balanced random allocation between control and treatment, stratified by store and day of the week where feasible.

Maintain separate rider capacity between experimental groups where operationally possible to reduce spillover and contamination.

### Control Group

Store-evening shifts continue with existing rider staffing levels, dispatch procedures and order allocation practices.

### Treatment Group

Store-evening shifts receive a predefined increase in rider capacity relative to normal staffing.

The staffing increase should be determined before the experiment using operational feasibility and demand forecasts.

Other operational policies should remain consistent between the groups.

### Primary Success Metric

On-time delivery rate:

On-time delivery rate = orders delivered in 10 minutes or less / orders with valid recorded delivery times.

The primary SLA definition remains delivery_min <= 10, consistent with Part A.

The historical evening on-time delivery rate of 54.2256% provides descriptive context, not a substitute for the contemporaneous randomised control group.

### Statistical Hypotheses

Let p_T represent the treatment group's on-time delivery probability and p_C represent the control group's on-time delivery probability.

H0: p_T <= p_C

Increasing evening rider capacity does not improve the on-time delivery rate.

H1: p_T > p_C

Increasing evening rider capacity improves the on-time delivery rate.

Significance level: alpha = 0.05.

Use a one-sided analysis of the difference in on-time delivery rates that accounts for randomisation at the store-evening-shift level, such as a cluster-aware randomisation test.

Analyse orders according to their originally assigned experimental group.

Determine the required number of shifts and experiment duration before launch using a predefined minimum practically important improvement, expected order volumes and statistical power.

### Guardrails

Monitor the strict on-time delivery rate, median delivery time and blank delivery-time share to ensure that improvements are not achieved through deterioration in other service or data-quality measures.

The overall historical reference values are:

- Strict on-time delivery rate: 65.0905%.
- Median delivery time: 9.0000 minutes.
- Blank delivery-time share after deduplication: (266 / 9000) x 100 = 2.9556%.

These are overall historical benchmarks rather than evening-specific experimental baselines.

Also monitor staffing costs, rider safety, order cancellations and service coverage as prospective operational guardrails.

### Decision Rule

Reject H0 if the prespecified one-sided p-value is below 0.05.

Recommend wider implementation only if the treatment demonstrates a practically meaningful improvement, satisfies the predefined guardrails and is operationally cost-effective.

Failure to reject H0 would indicate insufficient evidence of improvement, rather than proof that additional rider capacity has no effect.

### Correlation and Causation Caveat

The historical regression identifies an association between evening orders and longer delivery times, but it does not prove that inadequate rider capacity causes evening delays.

Other factors, including picking congestion and traffic, may contribute to the observed association.

A properly randomised experiment is therefore necessary to establish whether the proposed capacity intervention causes an improvement in delivery performance.

## Evidence and Analytical Limitations

The analysis uses synthetic data and must not be represented as verified real-world Blinkit performance.

The regression coefficients, residuals and savings estimates are conditional on the specified model and cleaning methodology.

Implementation costs, operational feasibility and causal intervention effects have not been measured.

The recommended priority sequence is a prescriptive managerial judgement informed by descriptive and regression evidence, subject to experimental validation.

## Source Files

- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_b_cell_table.csv
- outputs/part_b_band_table.csv
- outputs/part_b_category_table.csv
- outputs/part_b_cluster_table.csv
- outputs/part_c_results.txt
- outputs/part_c_regression.csv
- outputs/part_c_residual_by_cluster.csv
