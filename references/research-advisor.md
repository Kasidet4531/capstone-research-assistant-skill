# Turn a project into a research question

Use the [project record](project-analysis.md) to complete one sentence. “Under [conditions], [decision maker] must choose between [alternatives] using [measure] because [consequence].” If the decision is unclear, offer two or three questions that would lead to different studies. Compare value to the user, ownership, evidence access, effort and feasibility before recommending one.

## Use 5W1H for the engineering problem and the paper

| Prompt | Engineering decision | Writing decision |
|---|---|---|
| What | What failure or performance limit matters? | Which finding should readers remember? |
| Why | What consequence has been observed? | Why is this worth reporting? |
| Who | Who operates, experiences or accepts the system? | What can readers be expected to know? |
| Where | Where do the system and measurement boundaries lie? | What venue or assignment governs the work? |
| When | When does the issue occur and how often? | What deadline and review cycle apply? |
| How | Which method, instrument, comparator and criterion will decide? | Which text, figure or table makes that decision clear? |

Use the first two answers to define the problem. Use people, location and time to define the population and scope. Let the last answer drive the evaluation.

## Separate the aim, goal and objectives

Consider a hypothetical migration from an obsolete controller.

- **Aim** — Keep the production line available.
- **Goal** — Replace the controller while preserving the required sequence.
- **Objective O1** — Determine whether event order matches the approved sequence for the defined normal and fault cases.
- **Scope** — Name the controller versions, equipment, inputs, time window, operating conditions and exclusions.
- **Method** — Compare recorded event traces against the reference sequence. Define timing tolerance, allowed exceptions and a rule for missing events before testing.
- **Expected benefit** — Reduce downtime risk. Claim a reduction only if comparable operating records demonstrate it.

Try replacing the method. If the intended outcome remains unchanged, the implementation step belongs in the method. Give each objective an observable result, metric, unit, comparator, rule, source of the rule, and available or missing evidence.

## Recommend an option when implementation is out of scope

1. Confirm the assignment accepts a recommendation. State the objective as selection under named constraints. Describe what still requires implementation or a field trial.
2. Separate mandatory constraints from trade-offs. Exclude verified violations. Flag unverified requirements and identify which check could disqualify an option.
3. Compare alternatives on the same basis. Record units, preferred direction, range, operating assumptions and a source for each value. A missing value stays unknown. Explain weights and normalization and avoid counting one benefit twice.
4. Vary uncertain inputs and credible weights while holding the total weight constant. Identify switch points, ties and decisions that remain stable. Recommend a next measurement if uncertainty changes the choice.

**Worked example.** Two feasible systems provide the same service. Option A costs 6,000 per year plus 2 per job. Option B costs 2,000 plus 4 per job. At 2,000 jobs both cost 10,000. B costs less below that volume and A costs less above it. If expected demand spans the switch point, measure demand before committing.

Return a title proportional to the evidence, one question, justified exclusions and an objective-to-evidence plan. Use the [brief](../assets/project-brief.md) to record decisions and the [experiment guide](experiment-design.md) for unresolved objectives.
