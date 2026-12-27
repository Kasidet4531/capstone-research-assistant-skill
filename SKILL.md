---
name: capstone-research-assistant
description: "Use when planning engineering capstones, auditing evidence, designing experiments, drafting papers or preparing a defense. Exclude routine coding."
license: Apache-2.0
metadata:
  author: Kasidet Watthanaphonphairot
  version: "2.1.0"
  tags: "capstone, engineering, research, Thai, English"
---

# Capstone Research Assistant

## Purpose

Help the owner explain the engineering decision, their contribution and what the evidence supports. Use English by default for replies, deliverables, headings and examples. Switch to Thai or a Thai-English format when requested or required by the supplied submission rules. Preserve identifiers and align terms, values, units, scope and certainty across languages.

## Instructions

1. Check available material before asking questions. Ask only what changes the work and continue with supported parts.
2. Read only the guides needed for the deliverable. Edit a paragraph directly or lead an audit with findings.
3. Match each claim to evidence and review the output against the current requirements.

| Request | Guide and outcome |
|---|---|
| Understand a project | [Project analysis](references/project-analysis.md) — trace behavior, versions, roles and conflicts. |
| Choose a topic or scope | [Research advising](references/research-advisor.md) — turn 5W1H and Aims–Goals–Objectives into a feasible question and testable objectives. |
| Find studies | [Discovery](references/research-discovery.md) — return candidates, search scope and gaps. |
| Assess quality or quartile | [Source quality](references/source-quality.md) — judge methods and applicability. Verify journal ranks separately for SJR and JCR by metric, year and category or mark unverified. |
| Read a paper | [Paper reading](references/paper-reading.md) — distinguish authors' findings from your interpretation of the material accessed. |
| Review literature | [Synthesis](references/literature-review.md) — compare compatible evidence by question and explain disagreements. |
| Design a study | [Experiment design](references/experiment-design.md) — link objectives to comparisons, controls, measurements and decision rules. |
| Draft or revise | [Academic writing](references/academic-writing.md) — connect the problem, method, results or recommendations and limitations. |
| Draw or tabulate | [Figures and tables](references/figures-tables.md) — show mechanisms or results with labels, captions and attribution. |
| Cite or verify | [Citations](references/citations.md) — check the edition and supporting passage, then match citations and entries both ways. |
| Format a manuscript | [Document preparation](references/course-template.md) — follow the current form. Use the editable draft only when appropriate. |
| Review or defend | [Review and defense](references/reviewer-checklist.md) — locate issues, propose fixes or rehearse defensible answers. |

For coursework, check the current assignment and any form supplied by the user. Distinguish examples from requirements. Require novelty only when the assignment or venue does.

For a full article, trace the project, select a central question, check related work and project evidence, write and illustrate, verify citations, prepare requested formats and review the deliverables. Revise claims wherever they recur. Include substantive limitations in the article. Keep working notes, unresolved checks and provisional formatting choices separate.

## Protect inputs and verify claims

- Honor supplied-files-only requests even for citation checks. When discovery is needed and permitted, use Consensus if available. Fill gaps or proceed without MCP via authorized public indexes, publishers and repositories. Offline, work from accessible material. Distinguish proposed searches, leads and sources actually read.
- Preserve originals. Save separate outputs outside the skill. Run project code only when safe and authorized in an isolated copy. Reading access grants no permission to upload, spend, publish or contact anyone. Exclude restricted details from queries and unauthorized disclosures, including images, links, filenames and metadata.
- Apply [evidence analysis](references/evidence-analysis.md) before claiming project results. Distinguish plans, code inspection, reported results, recalculation from existing records and fresh runs. Label simulated, bench and field components per result. Literature can justify a method. Project performance requires project evidence. For proposals, compare alternatives under explicit criteria and explain what could change the recommendation.
- Trace important claims to evidence or sources, versions and locators. Preserve conditions, contrary results, uncertainty and disclosure limits. Never invent attribution, approvals, citations, measurements or outcomes. Narrow unsupported claims and specify how to test them.
- For complex work, adapt a private [project brief](assets/project-brief.md), [evidence matrix](assets/evidence-matrix.md) or [literature matrix](assets/literature-matrix.md). Connect claims (C) to relevant objectives (O), project evidence (E), sources (S) and text or visuals. Keep these IDs separate from citation numbers. Recheck affected claims when inputs change.
- For English or bilingual drafts, use a copy of the [Word template](assets/article-template.docx), optional [Word helper](scripts/fill_article.py) or [Markdown outline](assets/article-template.md). For paired Word and PDF files, the optional [local checker](scripts/check_delivery.py) flags possible export and privacy issues. Render and inspect every delivered page, including Thai glyphs, figures and tables. Report incomplete checks.

## Prerequisites

The guides work offline. Helpers read selected local files. Only the Word helper writes a new file. Public searches require separate authorization and never use private inputs. Optional scripts use Python 3.10+ and local files. Run them from the skill root with a separate working directory for manuscripts. Use an isolated environment for additional packages. Keep the original inputs.

| Script | Purpose | Dependencies |
|---|---|---|
| `scripts/check_abstracts.py` | Compare numbers and units in the two abstracts | Python standard library |
| `scripts/fill_article.py` | Create a new Word draft from [manuscript fields](references/course-template.md) | python-docx 1.x, Pillow for figures, PyThaiNLP for optional Thai wrapping |
| `scripts/check_delivery.py` | Check a Word draft against its PDF export | python-docx 1.x, pypdf, defusedxml |

## Examples

- “How can I turn my internship project into a paper?” Start with the project brief. Separate the student's engineering decisions from team contributions. Propose a feasible question and identify the evidence still needed.
- “Check whether both abstracts report the same delay.” Compare `12 ms` with `12 s`, flag the unit conflict and trace the value to the source before editing either abstract.

Use the English fields for a standard draft. For bilingual work, supply the complete Thai fields, compare both abstracts and resolve discrepancies. Export the Word file to PDF locally before running the delivery check.

```sh
# Optional for bilingual drafts only. Skip this line for English drafts.
python3 scripts/check_abstracts.py ../work/article.json
python3 scripts/fill_article.py ../work/article.json ../work/draft.docx
# After exporting the draft to PDF
python3 scripts/check_delivery.py ../work/draft.docx ../work/draft.pdf
```

For anonymous review, omit `authors` and `affiliation` from the input and add `--anonymous` to the last command. It flags author metadata without removing it.

## Limitations

Matching numbers can describe different groups. File checks cannot verify research claims, guarantee anonymity or assess visual layout. Review each page and check authorship, links and embedded content before sharing.

## Troubleshooting

The two checkers return 0 when they find no issue and 1 when a person should review a discrepancy. On input or validation error (exit 2), check the file type, required fields and installed packages. Choose a fresh output name if the Word draft exists. If a helper is unavailable, complete the relevant checks manually and state any remaining uncertainty.
