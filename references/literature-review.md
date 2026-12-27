# Synthesize literature to support a design choice

Start with a question that could change the approach. For example, which filter reduces false alarms while retaining sensitivity to short events? For individual summaries use the [reading guide](paper-reading.md). For synthesis, organize findings around competing explanations or decisions.

## Establish comparability

- Group studies by question, baseline, data source and conditions. Compare independent units, sample size, outcome definition, time horizon, numerator, denominator, aggregation, direction, uncertainty and failure cases. Link repeated reports of the same data.
- For consistent findings, specify whether the studies agree on direction, magnitude or meeting a criterion. Avoid treating several correlated reports as independent confirmations.
- For conflicts, first test differences in baseline, setting, measurement, sample, bias and uncertainty. Report plausible explanations as hypotheses until the evidence distinguishes them.
- When outcomes differ, state which decision each study informs. Identify what would make a direct comparison possible. A shared unit alone rarely suffices for pooling.

## Build a paragraph around a finding

Lead with the shared finding or disagreement. Attribute each result to its source and conditions. Explain how those conditions constrain the proposed design, then identify a test that could resolve the uncertainty. Keep your inference distinct from the original authors' conclusions.

**Synthetic example**

> Under stable load, Study A found fewer false alarm events per hour after merging consecutive alerts. Study B found a lower fraction of windows containing false alerts. Both results suggest fewer false alarms, but event counts and window fractions measure different outcomes. Neither study establishes detection performance during a load change. The proposed evaluation will record both event rates and missed short events during transitions.

The scope of a gap is the material inspected. Prefer “The reviewed papers did not evaluate changes in load” unless a wider claim has support. Distinguish an unresolved scientific question from a local deployment or replication need. Connect the gap to a feasible [experiment](experiment-design.md) and preserve source locations in the [literature matrix](../assets/literature-matrix.md).
