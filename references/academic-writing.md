# Write an engineering paper from evidence

For a local edit, return the revised passage in the requested language. Preserve the author's meaning, attribution, units, claim strength and uncertainty. Flag only changes that materially affect the conclusion.

For a full paper, first state the decision, the author's contribution, the comparison and what the evidence supports in one sentence. A missing result is a reason to narrow the claim or propose an evaluation.

## Condense a project report

| Report material | What belongs in the paper |
|---|---|
| Background and related work | Establish the affected user, baseline and consequence. Synthesize relevant alternatives, explain the gap and close with a testable objective and scope. |
| Design and procedure | Explain the alternative selected, governing mechanism, configuration, comparator, independent units, controls, measurements, criteria and analysis. Keep implementation detail that affects reproducibility. |
| Results | Answer each objective with [verified evidence](evidence-analysis.md). Give estimates, units, denominators, variability, conditions, failures and missing cases. Point to the most informative exhibit. |
| Discussion and conclusion | Compare the result with prior work. Separate plausible explanations from demonstrated causes. State the practical consequence, limits, unresolved question and next test. |

For development work, specify an observable acceptance behavior. For example, require a recorder to associate each event with its identifier and time under the agreed workload. Describe implementation separately from acceptance evidence.

For a recommendation, present constraints, criteria, traceable input values, trade-offs and sensitivity. If implementation has not occurred, identify the chosen option and its conditions, then describe how to validate it. Avoid reporting expected benefits as observed outcomes.

## Match the verb to the evidence

These sentences are illustrative only.

| Basis | Defensible sentence |
|---|---|
| Design intent | The team designed the filter to reduce false alerts. |
| Code inspection | The code sets the retry delay to 200 ms. |
| Recalculation | The median delay recalculated from the archived simulation log was 8 ms. |
| Mixed-system test | In the laboratory, the physical controller issued a stop command to a simulated pump. |
| Before-and-after observation | Mean waiting time fell from 12 to 9 seconds after the change. Workload also changed, so the contribution of the update remains uncertain. |

Name the estimate, sign convention, units and interval type. An interval spanning zero can include both benefit and harm. Interpret the plausible range against a practical threshold. A nonsignificant difference does not establish equivalence. Keep exceptions visible when a safety or acceptance rule depends on individual failures.

## Finish the title and abstract last

Choose a title that identifies the engineering decision, method or context. Include simulation when results depend on a model. Avoid promising deployment, optimization or superior performance beyond the tested range.

Write a self-contained abstract. State the problem and objective, comparison and conditions, main result with units, and a bounded conclusion. For proposals identify the evaluation plan. Use searchable keywords that add information.

Use English by default. For a requested Thai version, agree on technical terms and introduce essential English equivalents on first use. Preserve identifiers, product names, equations and units. For bilingual abstracts, compare the objective, groups, value-to-group assignments, signs, denominators, qualifications and scope sentence by sentence. The [quantity checker](../scripts/check_abstracts.py) can catch unit conflicts but cannot decide semantic equivalence.

Use the [Markdown outline](../assets/article-template.md) or [Word workflow](course-template.md) if the destination permits it. Remove unused placeholders and working notes. Verify [citations](citations.md), displays and the final claims after every substantial edit.
