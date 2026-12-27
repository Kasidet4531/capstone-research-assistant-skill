# Match each claim to its evidence

For each objective O, map a proposed claim C to project records E and external sources S in the [evidence matrix](../assets/evidence-matrix.md). Include contradictory evidence. Keep the verification method separate from the setting in which the observation arose.

## Identify what was checked

| Evidence | Wording it supports |
|---|---|
| Plan, requirement or specification | State the target, who set it and the intended conditions. |
| Implementation or test definition | Describe the behavior the code implements or the case the test is designed to exercise. Execution needs its own record. |
| Existing report or log | Attribute the result to the record. State which portion you inspected. |
| Recalculation | Identify inputs, filters, formula and differences from the report. Reusing a run does not add an independent observation. |
| Fresh execution | Record the [authorized scope](project-analysis.md), revision, environment, inputs, command or procedure, outcome and failure cases. |

For recommendations, retain the alternatives, constraints, comparable inputs and [conditions that change the choice](research-advisor.md). For simulations, document assumptions, model version, scenario inputs and validation evidence. For a bench test, name the physical equipment, settings, workload, instrument, repeats and acceptance criteria. For field claims, identify the installed version, deployment window, acceptance record, user population and authorized operating data.

**Mixed-system example.** A physical controller sent the expected stop signal to a simulated conveyor. This supports a statement about the controller output in the tested scenarios. Physical stopping distance, mechanical response and production reliability remain unmeasured.

## Audit the numbers

1. Reconcile totals against available records. Inspect signs, units, precision, footnotes, duplicates, missing values, exclusions, dates and denominators. Separate independent units, repeated readings and rows. Link reports drawn from the same run.
2. Choose the estimand before pooling. With one error in two attempts and one in eight, the pooled rate is 2/10 or 20%. The equally weighted mean of group rates is 31.25%. Explain which question the number answers. A zero or unknown denominator leaves the rate undefined.
3. Match baseline versions, effective settings, workload, concurrency, output correctness and start and end points. Distinguish processing time, waiting time, end-to-end latency, throughput and sampling interval. Fewer steps alone do not establish a time saving.
4. Show both values, the units and direction. For a positive baseline on a ratio scale, relative reduction is (baseline − new) / baseline × 100%. A drop from 10% to 8% is 2 percentage points or a 20% relative reduction. Avoid relative changes from zero or an arbitrary origin.

## Resolve uneven coverage

- **Partial tests.** Report planned, observed, passed, failed and indeterminate cases separately. Explain exclusions and the denominator of each rate.
- **Summary only.** Attribute reported values and list calculations that cannot be repeated. Retain missing uncertainty as a limitation.
- **Partial overlap.** Compare only compatible groups. Show how many records remain and how the restricted population changes the claim.
- **Uncertain independence.** Investigate group overlap, preprocessing and tuning against the test set. Limit generalization until a genuinely independent evaluation is available.
- **Conflicting results.** Preserve both values and locators. Compare original and transcribed values, versions, rounding, time windows and units before selecting one. If unresolved, explain how each answer would change the decision.

Write a bounded conclusion including negative outcomes, decision-relevant uncertainty and the [next observation needed](experiment-design.md). Recheck each appearance in the title, abstract, figures and conclusion.
