# KPI Tree - Blinkit Delivery SLA Diagnostic

## Business Objective

Improve the proportion of orders delivered within the 10-minute
delivery promise across Mumbai and Bengaluru while maintaining
delivery performance and data completeness.

## North Star KPI

| Metric | Formula | Current value | Accountable owner | Business significance |
|---|---|---|---|---|
| On-time delivery rate | mean(on_time) × 100 | 77.9025% | Regional Operations Director | Measures the proportion of clean orders delivered in 10 minutes or less and directly reflects fulfilment of the delivery promise. |

## Influencing Metrics

| Metric | Formula and calculation | Current value | Accountable owner | Relationship with North Star |
|---|---|---|---|---|
| Evening peak order share | (evening_peak_orders / rows_clean) × 100 = (2757 / 8734) × 100 | 31.5663% | Workforce Planning Manager | A higher concentration of evening orders may create capacity pressure and reduce on-time delivery performance unless staffing and rider availability are aligned with demand. |
| Fruits and vegetables order share | (fruits_veg_orders / rows_clean) × 100 = (1891 / 8734) × 100 | 21.6510% | Dark Store Fulfilment Manager | Additional product selection, quality inspection and packing requirements may increase fulfilment time, potentially reducing on-time delivery performance. |
| Mean delivery time | mean(delivery_min) | 8.7362 minutes | Last-Mile Operations Manager | Reducing average delivery time through operational improvements may increase the proportion of orders meeting the SLA, depending on the distribution of delivery times. |
| Daily clean order volume | rows_clean / distinct_order_dates = 8734 / 28 | 311.9286 orders per day | Capacity Planning Manager | Higher daily order volumes without corresponding fulfilment capacity may create operational congestion and reduce the on-time delivery rate. |

## Guardrail Metrics

| Metric | Formula and calculation | Current value | Desired direction | Accountable owner | Risk from pursuing the North Star |
|---|---|---|---|---|---|
| Strict on-time delivery rate | mean(on_time_strict) × 100 | 65.0905% | Maintain or increase | Delivery Performance Manager | Focusing exclusively on the inclusive 10-minute SLA could allow deliveries to shift towards exactly 10 minutes, improving the primary SLA while weakening strict SLA performance. |
| Median delivery time | median(delivery_min) | 9.0000 minutes | Maintain or decrease | Dispatch Operations Manager | Prioritising orders close to breaching the SLA could divert resources from other orders and increase the typical delivery time despite improvements in the primary SLA. |
| Blank delivery time share | (blank_delivery_min / rows_after_dedupe) × 100 = (266 / 9000) × 100 | 2.9556% | Maintain or decrease | Data Quality Manager | Pressure to improve reported SLA performance could encourage the omission of delayed delivery records, artificially increasing the reported on-time rate while reducing data completeness. |

## Analytical Classification

This KPI tree is descriptive because it summarises observed
operational performance, while Part C extends the analysis through
regression-based estimation of delivery-time relationships and
the prioritisation of candidate operational interventions.

## Interpretation and Limitations

The influencing metrics represent operational hypotheses rather
than established causal relationships. Higher order volumes or
category-specific demand should inform capacity and process
improvements rather than automatically justify demand reduction.

The accountable owners are proposed functional roles for the
operational decision framework.

The analysis is based exclusively on the synthetic dataset
provided for the capstone and does not represent actual Blinkit
operational performance.

## Data Source

All numerical values are taken directly from, or calculated
using the verified results in `outputs/part_a_results.txt`.

The analytical sample contains 8,734 clean orders across
28 distinct order dates in Mumbai and Bengaluru.

