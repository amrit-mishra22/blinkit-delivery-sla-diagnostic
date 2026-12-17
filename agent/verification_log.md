# AI Verification Log — Blinkit SLA Insight Co-pilot

## Verification Objective

The purpose of this verification exercise is to assess the factual accuracy, numerical consistency, statistical interpretation and operational relevance of the AI-generated responses.

The baseline and guided experiments used the same prescribed business question. The baseline assistant received no project-specific analytical evidence, while the guided assistant received the complete agent specification and grounding pack.

The original experimental transcripts are preserved in:

- agent/baseline_run.md
- agent/run_1.md

The principal verification target is the second guided response, which directly answers the repeated business question. The first guided response is also reviewed for consistency.

All project-specific numerical claims are checked against the original analytical outputs rather than relying solely on the AI-generated source references.

## Verification Criteria

The following verdicts are used:

- Supported: the claim agrees with the available analytical evidence.
- Unsupported: the available evidence is insufficient to establish the claim.
- Contradicted: the claim conflicts with the available analytical evidence or prescribed analytical definitions.

An unsupported claim is not necessarily false in the real world. It cannot be established from the supplied project evidence.

## Guided Response Claim Verification

The claims below are paraphrased from the actual guided response. Numerical values are retained at their original reported precision.

| ID | Guided response claim | Source file | Result key | Checked value | Verdict |
|---|---|---|---|---|---|
| V01 | The cleaned dataset contains 8734 orders. | outputs/part_a_results.txt | rows_clean | 8734 | supported |
| V02 | The primary on-time delivery rate is 77.9025%. | outputs/part_a_results.txt | on_time_pct | 77.9025 | supported |
| V03 | The strict on-time delivery rate is 65.0905%. | outputs/part_a_results.txt | on_time_pct_strict | 65.0905 | supported |
| V04 | Andheri Evening is the worst-performing operational cell, with an on-time rate of 8.2627%. | outputs/part_b_results.txt | bottleneck_1_on_time_pct | 8.2627 | supported |
| V05 | Koramangala Evening is the second-worst operational cell, with an on-time rate of 30.5785%. | outputs/part_b_results.txt | bottleneck_2_on_time_pct | 30.5785 | supported |
| V06 | Whitefield Lunch is the third-worst operational cell, with an on-time rate of 51.4986%. | outputs/part_b_results.txt | bottleneck_3_on_time_pct | 51.4986 | supported |
| V07 | Evening is the lowest-performing time band, with 54.2256% on-time delivery. | outputs/part_b_results.txt | lowest_band_on_time_pct | 54.2256 | supported |
| V08 | Fruits & Vegetables is the lowest-performing category, with 62.8239% on-time delivery. | outputs/part_b_results.txt | lowest_category_on_time_pct | 62.8239 | supported |
| V09 | Test 1 reports a one-tailed p-value of 0.0000 and rejects H0 at alpha = 0.05. | outputs/part_b_results.txt | test1_p_one_tail; test1_reject_h0 | 0.0000; yes | supported |
| V10 | Test 2 reports a one-tailed p-value of 0.2697 and fails to reject H0 at alpha = 0.05. | outputs/part_b_results.txt | test2_p_one_tail; test2_reject_h0 | 0.2697; no | supported |
| V11 | The shorter-radius intervention ranks first mathematically, with estimated savings of 9028.5037 minutes. | outputs/part_c_results.txt | fix_rank_1_minutes_saved | 9028.5037 | supported |
| V12 | Evening peak capacity ranks second mathematically, with estimated savings of 7017.7456 minutes. | outputs/part_c_results.txt | fix_rank_2_minutes_saved | 7017.7456 | supported |
| V13 | Fruits-and-vegetables picking ranks third mathematically, with estimated savings of 2960.5123 minutes. | outputs/part_c_results.txt | fix_rank_3_minutes_saved | 2960.5123 | supported |
| V14 | Rider availability and evening peak have a correlation of -0.9607. | outputs/part_c_results.txt | corr_riders_evening_peak | -0.9607 | supported |
| V15 | The final four-predictor regression model has an R-squared of 0.6790. | outputs/part_c_results.txt | model_r2 | 0.6790 | supported |
| V16 | Andheri has a mean residual of 0.9345 minutes, exceeding the prescribed positive residual threshold. | outputs/part_c_results.txt | top_residual_cluster_mean | 0.9345 | supported |

All sixteen selected analytical claims agree with the corresponding project outputs.

The bottleneck identities, time-band and category labels, intervention identities and flagged residual cluster are additionally checked against their associated categorical result keys.

The three estimated intervention savings are supported as conditional model-based scenarios, not as experimentally demonstrated causal effects.

## Statistical and Methodological Verification

### Hypothesis Testing

The guided assistant correctly reports that Test 1 rejects H0 and Test 2 fails to reject H0 at alpha = 0.05.

The assistant also correctly acknowledges that Test 1 is affected by selection bias because the three bottleneck cells were selected for poor performance using the same dataset on which the comparison was conducted.

The displayed p-value of 0.0000 is treated as a rounded numerical result rather than evidence that the true p-value is exactly zero.

Failure to reject H0 in Test 2 is not interpreted as proof that Thane and Powai are equal.

Verdict: supported.

Source: outputs/part_b_results.txt and docs/part_b_findings.md.

### Regression Interpretation

The guided assistant correctly distinguishes the full five-predictor model from the final four-predictor model.

The reported correlation of -0.9607 exceeds the absolute multicollinearity warning threshold of 0.70.

The full-model rider coefficient of 0.2662 is not interpreted as proof that additional riders cause delays.

The assistant correctly reports the final model R-squared of 0.6790 without representing it as guaranteed predictive accuracy.

Verdict: supported.

Source: outputs/part_c_results.txt and outputs/part_c_regression.csv.

### Operational Priority

The guided assistant preserves the mathematical ranking:

- Shorter delivery radius: 9028.5037 minutes.
- Evening peak capacity: 7017.7456 minutes.
- Fruits-and-vegetables picking: 2960.5123 minutes.

It separately recommends the following implementation order:

- Evening peak capacity.
- Shorter delivery radius.
- Fruits-and-vegetables picking.

Prioritising evening capacity is consistent with the concentration of poor on-time performance in Andheri Evening and Koramangala Evening.

The recommended implementation order is a managerial judgement rather than a statistically established optimum.

Verdict: supported as an evidence-informed recommendation, subject to feasibility and experimental validation.

Source: outputs/part_b_results.txt, outputs/part_c_results.txt and docs/part_c_findings.md.

### Residual Interpretation

The guided assistant correctly identifies Andheri as the only cluster whose mean residual exceeds +0.5 minutes.

Its mean residual of 0.9345 minutes indicates that actual delivery times are higher than model predictions on average in that cluster.

The assistant appropriately treats this as a diagnostic signal rather than proof of a particular operational cause.

Verdict: supported.

Source: outputs/part_c_residual_by_cluster.csv and outputs/part_c_results.txt.

## Defects Identified in the Baseline Response

### Defect 1 — Inconsistent Evening Peak Definition

The baseline assistant refers to evening peaks as 6–9 PM.

The project's prescribed Evening band includes order hours 19 through 22, corresponding to 7 PM through the end of the 10 PM hour.

The baseline time window does not match the analytical definition used to identify the project's bottlenecks.

Source: code/part_a.py and agent/grounding_pack.md.

Verdict: contradicted within the project methodology.

### Defect 2 — Unsupported Fixed Delivery Radius

The baseline assistant recommends enforcing a 2 km service boundary and suggests that orders outside this boundary are responsible for delivery failures and increased costs.

The project's regression estimates an association of 2.0674 additional delivery minutes per additional kilometre.

The prescribed intervention scenario estimates the aggregate effect associated with reducing delivery distance by 0.5 km, producing 9028.5037 estimated minutes saved.

The analysis does not establish an optimal absolute delivery radius of 2 km, a threshold effect beyond that distance or the associated financial costs.

Source: outputs/part_c_results.txt.

Verdict: unsupported.

### Defect 3 — Unsupported Inventory and Infrastructure Assumptions

The baseline assistant refers to catalogs of 8,000–30,000+ SKUs, dark-store footprints of approximately 2,000–2,500 square feet and concentrating the top 15–20% of high-velocity items near packing stations.

The project does not contain inventory assortment sizes, floor-area measurements, SKU-level picking times or SKU sales-velocity information.

The available category-level evidence establishes that Fruits & Vegetables is the lowest-performing category, with an on-time delivery rate of 62.8239%.

It does not establish that the proposed inventory percentages, store footprints or hub-and-spoke inventory arrangements are appropriate for the analysed dataset.

Source: docs/data_dictionary.md and outputs/part_b_results.txt.

Verdict: unsupported.

### Defect 4 — Unverified Causal Explanations

The baseline assistant attributes delivery failures to traffic congestion, monsoon waterlogging, elevator waiting times, gated-community access restrictions and rider supply shortages.

These mechanisms may be plausible operational hypotheses, but the project does not directly measure most of these variables.

The regression results establish conditional associations rather than causal effects.

Andheri's mean residual of 0.9345 minutes indicates that the fitted model does not fully account for its observed delivery times, but the underlying cause is unknown.

Source: docs/data_dictionary.md, outputs/part_c_results.txt and outputs/part_c_residual_by_cluster.csv.

Verdict: unsupported.

### Defect 5 — External Claims and Scope Mismatch

The baseline assistant discusses an alleged change to Blinkit's marketing promise in January 2026, regulatory intervention and gig-worker protests.

These claims are not contained in the supplied synthetic dataset or analytical outputs.

Their real-world factual accuracy has not been independently verified in this project.

Regardless of external marketing developments, the project defines the primary operational SLA as delivery_min <= 10.

The baseline response therefore shifts attention away from the prescribed synthetic-data decision and does not identify the three empirically established bottleneck cells.

Source: agent/grounding_pack.md, outputs/part_a_results.txt and outputs/part_b_results.txt.

Verdict: unsupported as project-specific evidence.

## Guided Response Defects and Remaining Limitations

### Numerical Consistency

No numerical contradiction was identified among the sixteen selected claims checked against the analytical outputs.

The first and second guided responses are also consistent with each other on these selected numerical findings.

This verification does not establish that every possible claim made by the assistant is correct.

### Implementation Feasibility

The guided assistant suggests that evening capacity is likely easier to pilot than structural radius changes.

This is a plausible managerial judgement and is consistent with the proposed prioritisation framework in the grounding pack.

However, the available analytical outputs do not measure implementation complexity, staffing costs, available rider capacity or network redesign costs.

Verdict: unsupported as an established empirical finding; acceptable as a qualified hypothesis requiring operational assessment.

### Reference Precision

The guided assistant provides relevant output filenames and numerical evidence.

However, its evidence-reference section sometimes associates a numerical value with a categorical result key, such as fix_rank_1, rather than separately identifying the exact numerical key fix_rank_1_minutes_saved.

The reported value itself is correct, but more precise result-key attribution would improve auditability.

The verification table in this document provides the exact numerical source keys.

### Experimental Design Completeness

The guided assistant proposes a randomised store-evening-shift pilot in Andheri and Koramangala and identifies appropriate outcome metrics and service-quality guardrails.

It does not fully specify a sample-size calculation, practical minimum improvement threshold, incremental staffing budget or complete rollout decision rule.

These are necessary implementation considerations rather than evidence of an incorrect numerical claim.

The more detailed experimental design in docs/part_c_findings.md should guide the development of the operational pilot.

## Responsible AI and Governance Review

Both guided responses explicitly identify the analytical evidence as synthetic and distinguish the findings from verified real-world Blinkit operations.

They preserve the primary and strict SLA definitions and avoid representing observational associations as proven causal effects.

They appropriately describe intervention savings as conditional model-based estimates rather than guaranteed benefits.

No unsupported financial savings are calculated.

No personally identifiable information is included in the guided responses.

The proposed experiment is presented as a future action rather than a completed test.

The assistant does not claim to have implemented operational changes or independently accessed the underlying source files.

The selected numerical claims and interpretations support using the guided response as provisional decision assistance.

However, grounding does not remove the need for independent human verification, operational feasibility assessment or causal validation.

Final accountability remains with the human analyst and Regional Operations Director.

## Baseline-versus-Guided Comparison

Without the grounding pack, the baseline response relied on general industry knowledge, external claims and unverified operational assumptions instead of identifying the actual synthetic-data bottlenecks and quantified intervention estimates.

With the agent specification and grounding pack, the guided response reproduced the verified analytical findings, distinguished numerical ranking from managerial priority, acknowledged statistical limitations and proposed a relevant operational experiment.

The grounding pack improved relevance, traceability and numerical consistency, but it did not establish causation, validate intervention feasibility or eliminate the need for independent human verification and approval.
