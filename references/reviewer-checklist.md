# Review a manuscript and rehearse a defense

Read once for the main answer. Then follow each consequential conclusion back through the method to the source. Lead with findings that could change the conclusion or block submission.

## Report actionable findings

Give the exact location, disputed wording, evidence and its locator, consequence, smallest useful correction and a way to verify the correction. Identify the manuscript version. Distinguish an error from missing evidence and a stylistic preference. If a check could not be performed, state the limitation.

**Synthetic example**

> The last sentence of the abstract claims that every command arrived within the deadline. Table 2 stops the timer at queue entry. This supports a statement about enqueue delay only. Narrow the wording or match command IDs against receiver timestamps and count missing acknowledgments.

## Choose checks by risk

- **Question and contribution.** Can the reader identify the user, problem, decision, author contribution, baseline and promised outcome? Does each objective have a method and a result or an explicit gap?
- **Method and results.** Reconstruct the key number from the [underlying records](evidence-analysis.md). Check conditions, unit of analysis, denominators, comparison direction, excluded cases, independence and uncertainty. Test the strongest competing explanation.
- **Consistency.** Compare the abstract, figures, tables, main text, conclusion and any translation. Look for swapped groups, altered units, causal language, unsupported generalization and claims based on unobserved conditions.
- **Sources and authorship.** Spot-check citations against primary material. Confirm versions, permissions, attribution, contribution boundaries, disclosure requirements and whether the author can explain each decision.
- **Delivery.** Compare the [actual files](course-template.md) with the current submission rules. Check pages, forms, anonymity, fonts, numbering, captions, links and embedded data.

When asked to score, use the stated rubric. Tie each score to evidence, preserve disqualifying conditions and identify items that cannot be scored. Do not invent an institutional grade.

## Practice a defense

Ask one question at a time. Wait for the owner's response. Identify what it establishes, what needs a locator and where the wording overreaches. Give a shorter version consistent with the evidence, then ask a follow-up that tests the unresolved assumption.

**Examiner** — When did timing start and stop?

**Candidate** — Table 2 measures time from sending the command to queue entry. We did not record receiver timestamps, so we cannot report end-to-end delay.

**Follow-up** — One command entered the queue without an acknowledgment. How would you determine whether it arrived?

Look for the same ID in the receiver log. A matched receipt establishes arrival, while the missing acknowledgment remains a separate issue. Without receiver evidence, preserve the unknown case. Explain how synchronized clocks, a defined timeout and paired event logs would improve the next trial.
