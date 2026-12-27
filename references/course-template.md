# Prepare the manuscript and check the exported files

Start with the current submission rules and a copy of the recipient's form. Check version, article type, required languages, anonymity, sections, page count, citations, figures, tables and file formats. Resolve conflicts that affect submission. Keep originals and private review notes separate.

## Choose a layout

When a form is unavailable, use the [Word template](../assets/article-template.docx) or [Markdown outline](../assets/article-template.md) as a working draft. Adapt the section structure for proposals, other venues and longer reports. If there are no results, describe a supported comparison or an evaluation plan when the assignment permits it.

The bundled template uses A4, 20 mm side margins, 22 mm top and bottom margins, two body columns with a 9 mm gap, full-width front matter and exhibits, and page numbers in the footer. It uses Times New Roman for Latin text and Angsana New for Thai text. These are editable defaults. Check the destination's font, length and keyword rules. Put a table title above its table and a caption below its figure unless instructed otherwise.

For manual editing, replace the placeholders in a copy. Delete unused language blocks, bylines for anonymous work and all instructional text. Use native heading styles and editable tables with repeated headers. Keep each image in line with its caption. For full-width exhibits, use continuous section breaks to return to two columns after the exhibit.

## Generate a draft

Run [fill_article.py](../scripts/fill_article.py) from the skill root with Python 3.10 or later and python-docx 1.x. Use approved UTF-8 JSON from a separate working folder. Check paths and URLs before using someone else's input. Use a fresh output name.

```sh
python3 scripts/fill_article.py ../work/article.json ../work/draft.docx
```

### Minimum English example

This synthetic fixture exercises the file format. Replace all text and the reference with verified content for a real paper.

```json
{
  "title_en": "Timing a simulated queue",
  "abstract_en": "A synthetic queue recorded a delay of 12 ms in one simulated run.",
  "keywords_en": ["simulation", "queue", "latency"],
  "intro": ["The fixture defines delay as time to queue entry [1]."],
  "methods": ["Subtract the issue timestamp from the queue entry timestamp."],
  "results": ["The simulated delay was 12 ms."],
  "discussion": ["One simulated event cannot establish field performance."],
  "references": [{"text": "Synthetic queue timing fixture for this example."}]
}
```

| Fields | Rules |
|---|---|
| `title_en`, `abstract_en`, `keywords_en` | Provide a title, a single paragraph without a label and a nonempty list of terms. English alone is sufficient. |
| `title_th`, `abstract_th`, `keywords_th` | Optional Thai equivalents. Supply all three together to request bilingual front matter. Prepare the translation yourself. |
| `body_language` | Use `en` or `th` for headings and exhibit labels. English-only input defaults to `en`. Complete bilingual input retains the earlier Thai-first layout unless you set `en`. This option does not translate body paragraphs. |
| `authors`, `affiliation` | Optional verified strings. Omit both for anonymous review. The primary title and author populate Word properties if each fits the 255-character limit. Longer values remain in the body. |
| `intro`, `methods`, `results`, `discussion` | Nonempty lists of paragraphs. Within a section, follow each `{"heading":"2.1 Measurement"}` with a paragraph. Include the conclusion in the discussion. |
| `tables`, `figures`, `results_after` | Optional. The helper inserts tables, then figures, then further results text. The older singular `table` object is also supported. Choose one table format. Adjust interleaving by hand in a copy. |
| `references` | Ordered list of objects with required `text` and optional HTTP(S) `url`. The helper adds numbers. Draft manually if verified sources are unavailable. |

### Optional exhibits

Merge the following fields into the top-level object only when the corresponding files and data are available.

```json
{
  "tables": [{
    "caption": "Delay under the simulated workload",
    "headers": ["Case", "Events", "Delay (ms)"],
    "rows": [["A", 1, 12]],
    "align": ["left", "right", "right"],
    "widths": [2, 1, 1],
    "note": "Synthetic data from a single run."
  }],
  "figures": [{
    "path": "figures/timeline.png",
    "caption": "Simulated command and queue timestamps",
    "alt": "The command enters the queue 12 ms after issue.",
    "width_mm": 130
  }]
}
```

- Give every row the same number of values as the header. Cells accept text and finite numbers. Optional widths are positive relative weights. Alignment accepts left, center or right.
- Use Pillow for still PNG or JPEG images up to 25 million pixels. Resolve paths below the JSON folder with forward slashes. Avoid parent traversal, symlinks and URLs. When calling `render` directly, supply `image_dir`. The default width is 145 mm, the maximum width is 170 mm and the maximum proportional height is 210 mm.
- The helper applies EXIF orientation, composites onto white and re-encodes pixels as PNG. Review colors, visible identifiers, captions, alt text and permissions yourself. Check fixed figure and table numbers after rearranging exhibits.
- Use one number per citation with whitespace before the first bracket, such as `method [1], [2]`. Tokens such as `samples[0]` are interpreted as indexing. The helper checks order of first mention in the body, captions, notes and cells. It checks some URL syntax without opening links. [Verify the actual sources](citations.md).
- For Thai line breaks, install PyThaiNLP with a local dictionary and add `--thai-wrap` only if required. It inserts zero-width opportunities in selected paragraphs, which can affect search and copying. Retain the source JSON.

### Optional bilingual check

With both abstracts present, run `python3 scripts/check_abstracts.py ../work/bilingual.json`. The checker compares written numbers and common units. It can flag 12 ms versus 12 s. It cannot convert units, detect every swapped group or establish semantic equivalence. Compare signs, denominators, conditions and uncertainty against the source. English-only drafting skips this check.

## Export and inspect

1. Update fields and page numbers in Word or LibreOffice. Export a new PDF locally. If using a separate renderer, inspect the file that will actually be submitted.
2. If a font is unavailable, inspect font substitution and embedding. For a draft on macOS, a temporary Fontconfig rule can map Angsana New to an installed Thai font such as Thonburi. Limit overrides to the render process. Repeat with required fonts for submission.
3. Inspect every page at print size. Check headings, column flow, diacritics, equations, units, table borders and repeated headers, figure placement and [captions](figures-tables.md). Check that the last page contains content and all references appear. Search and copy sample text from the PDF.
4. Review both files for bylines, properties, comments, tracked changes, hidden text, cropped images, embedded objects and link targets. Remove restricted content from release copies. State any missing checks.

## Check the pair locally

With python-docx 1.x, pypdf and defusedxml installed, run the [delivery checker](../scripts/check_delivery.py) on a pair you are authorized to inspect.

```sh
python3 scripts/check_delivery.py ../work/draft.docx ../work/draft.pdf
```

Add `--anonymous` only for anonymous review. This flags populated author and last-editor fields and annotation authors. It does not redact them.

The JSON report uses one-based page, body-paragraph and table-cell positions. Blank paragraphs count. Exit 1 means review the flagged positions, mismatched links, comments or embedded material. Exit 2 means inspection could not finish. Exit 0 still requires visual inspection. Text spanning pages, columns and image-only PDFs can confuse matching. Duplicate text, text in images and identifiers outside checked fields can escape detection. Never delete a page or release a file automatically on the strength of a report. Finish with the [review checklist](reviewer-checklist.md).
