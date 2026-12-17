# Executive Memo — Blinkit Delivery SLA Diagnostic

**To:** Regional Operations Director, Blinkit

**From:** Business Analytics Team

**Date:** 17 December 2026

**Subject:** Prioritising delivery SLA improvements in Mumbai and Bengaluru

## Problem

The synthetic dataset records an overall on-time delivery rate of 77.9025% across 8734 clean orders. Performance deteriorates sharply in Andheri Evening (8.2627%), Koramangala Evening (30.5785%) and Whitefield Lunch (51.4986%). Operations must prioritise interventions that address these concentrated service failures rather than relying on network-wide averages.

## Challenge

After deduplication, 266 orders had missing delivery times, while impossible delivery and distance values required correction. The bottleneck hypothesis test overstates independent evidence because the worst cells were selected from the same dataset. Rider availability and evening peak are strongly correlated (-0.9607), limiting separate interpretation of their effects. Andheri's mean residual of 0.9345 minutes indicates unexplained delays: cause unknown. Regression associations do not establish causation.

## Resolution

Prioritise three interventions in the following implementation order:

- Evening peak capacity: 7017.7456 estimated minutes saved; directly addresses the two worst-performing cells.
- Shorter delivery radius by 0.5 km: 9028.5037 estimated minutes saved; the largest mathematical benefit, but subject to network feasibility.
- Fruits and Vegetables picking improvements: 2960.5123 estimated minutes saved; targets the lowest-performing product category.

These are conditional model-based estimates, not guaranteed or additive savings. The priority could change if staffing costs, rider availability or pilot results demonstrate that evening capacity is less feasible or effective than radius reduction.

By 4 January 2027, the Workforce Planning Manager should prepare a randomised store-evening-shift pilot in Andheri and Koramangala for director approval. Compare treatment and control on-time delivery rates using the inclusive SLA at alpha = 0.05, while monitoring strict SLA performance, median delivery time, missing delivery records and rider safety.

All findings relate exclusively to synthetic data.

**Evidence:** outputs/part_a_results.txt; outputs/part_b_results.txt; outputs/part_c_results.txt.
