# Data Dictionary - Blinkit Delivery SLA Diagnostic

## Dataset Overview

The source dataset, `data/orders_raw.csv`, contains 9,060
raw order records across 12 dark stores, six geographical
clusters and two cities: Mumbai and Bengaluru.

The observation period covers 28 days, from 5 October
to 1 November 2026. The dataset contains 10 original
columns and is intended to represent one record per order,
subject to the removal of exact duplicate records.

## Raw Dataset Data Dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Identifier assigned to each order | Integer; 1–9000; expected to be unique | Order Management | 60 exact duplicate order records were identified. Retaining these records would inflate order volumes and potentially distort SLA performance metrics. |
| orders_raw.csv | store_id | Identifier of the dark store serving the order | Integer; 1–12 | Dark Store Operations | Aggregating stores without accounting for differences in order volumes may conceal individual store-level bottlenecks. |
| orders_raw.csv | cluster | Geographical dark-store cluster serving the order | Standardised values: Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout | Regional Operations | Inconsistent spelling, capitalisation and whitespace produced 17 distinct raw labels representing six standardised clusters. Uncorrected labels would fragment cluster-level aggregations and distort bottleneck identification. |
| orders_raw.csv | city | City in which the order is served | Mumbai, Bengaluru | City Operations | City-level aggregation may conceal underperforming cluster and time-band combinations, limiting the identification of localised operational bottlenecks. |
| orders_raw.csv | category | Product category associated with the order | Standardised values: Dairy & Bread, Fruits & Vegetables, Snacks & Beverages, Personal Care, Household | Category Management | Inconsistent spelling and formatting produced 10 distinct raw labels representing five standardised categories. Uncorrected labels would distort category-level performance comparisons. |
| orders_raw.csv | order_ts | Timestamp at which the order was placed | Text; YYYY-MM-DD HH:MM:SS; 5 October to 1 November 2026; order hours 06–22 | Order Platform Engineering | Incorrect timestamp parsing or hour extraction may assign orders to incorrect operational time bands and distort peak-hour performance analysis. |
| orders_raw.csv | items | Number of items included in the order | Positive integer; observed range 1–12 items | Store Fulfilment | Item count alone does not capture differences in product-specific picking and packing complexity, potentially limiting its explanatory power in delivery-time analysis. |
| orders_raw.csv | distance_km | Distance from the serving dark store to the customer | Kilometres; observed raw range 0.3–33.0; values above 10 classified as impossible | Last-Mile Logistics | 42 impossible distance values exceeding 10 km were identified after duplicate removal due to incorrect unit entry. These values may distort distance averages and regression coefficients. |
| orders_raw.csv | riders_per_open_order | Number of riders online per open order at the time of order placement | Ratio; riders per open order; observed range 0.2–1.8 | Rider Workforce Planning | Rider availability may be strongly associated with evening peak hours, creating multicollinearity and limiting the ability to isolate individual regression effects. |
| orders_raw.csv | delivery_min | Elapsed time from order placement to delivery | Minutes; observed non-blank raw range 3–190; values above 90 classified as impossible | Delivery Operations | After duplicate removal, 266 missing delivery times and 23 impossible values exceeding 90 minutes were identified. Missing observations may introduce selection bias, while impossible values may distort SLA rates, delivery-time averages and regression estimates. |

## Data-Quality Assessment Basis

All mandatory defect counts are sourced from
`outputs/part_a_results.txt`.

The original dataset contains 9,060 records, including
60 exact duplicate records. Duplicate removal produces
9,000 observations.

The original raw dataset contains 267 missing delivery
times, of which one belongs to a duplicate record.
Consequently, the prescribed post-deduplication defect
count is 266.

Distinct cluster and category counts represent unique
raw spellings rather than the number of affected rows.

Impossible delivery times and distances are identified
using the thresholds prescribed in the capstone brief.

After applying the prescribed cleaning rules, the
analytical dataset contains 8,734 observations.

## Scope and Limitations

This dictionary documents the 10 original dataset columns.
Derived analytical variables are implemented separately
in `code/part_a.py`.

The owning teams represent proposed functional
accountabilities for the operational decision framework.

Risks identified for columns without planted defects
represent potential analytical limitations rather than
confirmed data errors.

The dataset is synthetic and does not represent actual
Blinkit operational records.
