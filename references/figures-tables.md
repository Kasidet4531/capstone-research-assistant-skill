# Design figures, tables and system diagrams

Start with a sentence the reader should be able to verify. For example, “Which stage accounts for most of the end-to-end delay?” Choose a visual only if it helps the reader answer that question.

| Reader's question | Recommended form and minimum information |
|---|---|
| Which component does what? | A block diagram showing system boundaries, responsibility, inputs, outputs, direction, signal types and feedback. Distinguish existing, new, physical and simulated parts. |
| What happens when conditions change? | A state diagram with initial state, transition guards, actions, timeouts, faults and recovery. Use a timing diagram for event order and delay. |
| Where was the measurement taken? | A test setup distinguishing the device, stimulus, reference, instrument, sampling points, clock and controlled factors. |
| How do groups vary? | Individual observations or distributions by group, sample size and a definition of intervals. Join only genuine pairs. |
| How does the response evolve? | A time axis with units, sampling interval, important events, missing segments, limits and the source of each trace. |
| Which classes get confused? | A confusion matrix with true and predicted axes, per-class counts, positive class, normalization denominator and threshold. |
| Which alternative meets the requirement? | An editable table with conditions, direction, units, criterion, estimates and sources. Mark missing values explicitly. Zero is a measured value. |

Use bars when length represents magnitude and start them at zero. Use a dot plot for small differences where a truncated bar would mislead. Label log scales, transformations, outliers, error bars and all changes of scale. Distinguish methods with patterns, markers or direct labels as well as color.

## From source to caption

1. Maintain a private trace from figure ID to claim C, record E or source S, input range, calculation and version. Retain editable source material where permitted.
2. Reconcile every displayed value with the original, including extremes, exclusions and failed cases. Confirm labels, arrows, units, signal directions and symbols against the design.
3. Introduce each exhibit by number and explain what to notice and what it cannot establish. Use the venue's caption rules. In the bundled layout, table titles go above tables and figure captions below images.
4. A useful caption pattern is “Figure 2. Simulated response time by load for [model version]. Points show [independent unit], bars show [interval] and the dashed line marks [criterion and source].” Replace all fields with verified information.
5. Use only authorized data and artwork. Review labels, backgrounds, metadata, cropped content, links and identifiers. Credit the data source, adaptation and permissions. Write alt text describing the important relation or trend.
6. Inspect the final export at print size in color and grayscale. Check text, symbols, Thai marks when applicable, line weights, arrows, table edges, repeated headers, captions and page breaks. See the [delivery guide](course-template.md).
