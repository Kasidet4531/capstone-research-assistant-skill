# Design an evaluation that can answer the question

Start with the decision that a result could change. [Audit the available records](evidence-analysis.md) first. If they cannot resolve the decision, describe the smallest informative additional test.

## Plan one evaluation per objective

Record each objective in the [project brief](../assets/project-brief.md).

1. Specify who or what the result applies to, the operating range, the factor being changed, the comparator, the independent unit and the outcome.
2. Define the start and end events, instrument, resolution, sampling, units, numerator, denominator and aggregation. For a time limit, decide whether it applies to each event, a percentile or an average. Specify what happens when an end event is missing.
3. Set the acceptance rule, direction, threshold and source before inspecting results. Distinguish contractual requirements from proposed thresholds. Explain how multiple criteria combine, which failures override the average and when evidence will be inconclusive.
4. Plan to record unit ID, block, actual order, conditions, revision, effective settings, timestamps, raw readings, failure reason, exclusions and deviations. Preserve the original data and transformation steps.

## Make the comparison fair

Use a credible baseline, the same workload, quality requirements, measurement boundaries and resource budget. Hold unrelated changes constant or identify them as confounders. Compare outputs for correctness before speed.

Block on shifts, machines, lots or operators. When feasible, apply both conditions to the same unit, randomize or counterbalance order and allow recovery between trials. Explain warm-up, drift, learning and carryover.

Identify the unit assigned independently to a condition. Treat repeated readings on that unit as repeated measurements. Report the number of units, readings per unit and aggregation separately. Plan sample size around required precision or the smallest meaningful effect, expected variation, power and possible losses. If data are scarce, label a pilot and report uncertainty.

## Select checks for the dominant risks

### Controllers and simulation

- Define initial state, inputs, expected transitions, timing tolerances, outputs and reset behavior. Cover normal operation, boundaries, faults and recovery. Keep live equipment outside unapproved tests.
- Verify model behavior against its specification, then assess whether the model represents the operating setting using independent observations. Mark each physical and simulated component.
- For stochastic runs record initialization, warm-up exclusions, duration, random seeds, replications and convergence checks. If comparing methods with matched random inputs, retain the pairing.

### Sensors and measurement

Pair each reading with a reference at the same event across the operating range. Define the sign of error, calibration, resolution, synchronization and missing-pair policy. Check bias, repeatability, drift, absolute error and agreement at decision boundaries. Correlation alone is insufficient for agreement. Account for reference uncertainty when judging tolerance.

### Machine learning and visual inspection

1. Decide what will be new at deployment, such as a unit, lot, site or future time period. Split on that boundary before augmentation. Keep related frames, duplicates and derived records together.
2. Fit preprocessing on training data. Use validation data for model and threshold selection. Freeze the pipeline before final testing. If test results informed a change, disclose the reuse and seek a fresh holdout.
3. Define the positive class, label source, adjudication of ambiguous cases, class balance and counts. Report the confusion matrix, denominators and error costs. Include condition-specific failures, latency and load where relevant.

## Interpret the comparison

Use within-unit differences for paired designs. Account for clusters, repeated observations and dependence. Show individual values or distributions, effect size and uncertainty alongside summary statistics. Predefine treatment of outliers and missing readings and show sensitivity to consequential choices.

Compare estimates and intervals with engineering limits. Equivalence requires a justified margin and an appropriate analysis. An inconclusive difference leaves equivalence unresolved. State which objectives pass, fail or remain open and what should be measured next.
