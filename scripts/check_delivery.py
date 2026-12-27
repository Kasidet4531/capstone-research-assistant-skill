#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Kasidet Watthanaphonphairot
# SPDX-License-Identifier: Apache-2.0
"""Flag possible Word/PDF export problems locally. Read-only, no OCR or rendering.

python scripts/check_delivery.py draft.docx draft.pdf [--anonymous]
Requires python-docx 1.x, pypdf and defusedxml. Inspect every page even when exit is 0.
"""
import argparse
from contextlib import redirect_stderr
from io import StringIO
import json
from pathlib import Path
import re
import unicodedata
from zipfile import ZipFile


def compact(text):
    return re.sub(r"[\s\u200b\u00ad\ufeff]", "", unicodedata.normalize("NFKC", text))


def without_page_numbers(texts):
    """Some exporters emit each footer first, even inside a split paragraph."""
    lines = [text.strip().splitlines() for text in texts]
    if len(lines) > 1:
        for edge in (0, -1):
            if all(page and page[edge].strip() == str(i) for i, page in enumerate(lines, 1)):
                for page in lines:
                    page.pop(edge)
                break
    return compact("".join(line for page in lines for line in page))


def hidden_or_revised(content):
    from defusedxml import ElementTree
    from docx.oxml.ns import qn
    revisions = {qn("w:" + tag) for tag in ("ins", "del", "moveFrom", "moveTo")}
    hidden = {qn("w:vanish"), qn("w:webHidden")}
    value = qn("w:val")
    for element in ElementTree.fromstring(content, forbid_dtd=True).iter():
        if element.tag in revisions:
            return True
        if element.tag in hidden and element.get(value, "1").lower() not in ("0", "off", "false"):
            return True
    return False


def inspect(word, pdf, anonymous):
    from docx import Document
    from pypdf import PdfReader

    doc = Document(word)
    reader = PdfReader(pdf)
    issues = {}
    texts, pdf_links, no_body = [], set(), []
    annotated, named = set(), set()
    for number, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        if not re.search(r"[^\W\d_]", text):
            no_body.append(number)
        texts.append(text)
        for ref in page.get("/Annots", []):
            annotation = ref.get_object()
            if annotation.get("/Subtype") != "/Link":
                annotated.add(number)
            if anonymous and annotation.get("/T"):
                named.add(number)
            if "/A" in annotation and "/URI" in annotation["/A"]:
                pdf_links.add(str(annotation["/A"]["/URI"]))
    if not texts:
        raise ValueError("No PDF pages")
    if no_body:
        issues["pages_without_body_text"] = no_body
    if annotated:
        issues["pdf_annotation_pages"] = sorted(annotated)
    if named:
        issues["pdf_annotation_author_pages"] = sorted(named)
    flat = compact("".join(texts))
    body = without_page_numbers(texts)
    if "\ufffd" in flat:
        issues["replacement_character"] = True

    def missing(values):
        return [i for i, text in enumerate(values, 1)
                if compact(text) not in flat and compact(text) not in body]

    paragraphs = [p.text for p in doc.paragraphs]
    cells = [c.text for t in doc.tables for row in t.rows for c in row.cells]
    for key, values in (("paragraphs", paragraphs), ("cells", cells)):
        positions = missing(values)
        if positions:
            issues[key + "_not_found"] = positions

    word_links = {r.target_ref for part in doc.part.package.parts
                  for r in part.rels.values() if r.is_external}
    if word_links != pdf_links:
        issues["different_link_targets"] = True
    if any(u.lower().startswith(("file:", "smb:", "\\\\")) for u in word_links | pdf_links):
        issues["local_or_shared_file_link"] = True
    with ZipFile(word) as archive:
        if any(re.search(r"^word/(?:comments|embeddings/|vbaProject)", name, re.I)
               for name in archive.namelist()):
            issues["word_comments_or_embedded_parts"] = True
        if any(hidden_or_revised(archive.read(name))
               for name in archive.namelist() if re.fullmatch(
                   r"word/(?:document|header\d+|footer\d+|footnotes|endnotes)\.xml", name)):
            issues["word_hidden_or_revised"] = True
    if reader.attachments:
        issues["pdf_attachments"] = True
    if anonymous:
        props = doc.core_properties
        if props.author or props.last_modified_by:
            issues["word_author"] = True
        xmp = reader.xmp_metadata
        if (reader.metadata and reader.metadata.author) or (xmp and xmp.dc_creator):
            issues["pdf_author"] = True
    return dict(pdf_pages=len(texts), word_paragraphs=len(paragraphs), word_cells=len(cells),
                author_check=anonymous, issues=issues, visual_review_required=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--anonymous", action="store_true",
                        help="Also flag nonempty author and last-editor fields")
    args = parser.parse_args()
    if any(p.is_symlink() or not p.is_file() for p in [args.docx, args.pdf]):
        parser.error("Expected two regular local files.")
    try:
        # Third-party reader warnings can include private strings from malformed files.
        with redirect_stderr(StringIO()):
            report = inspect(args.docx, args.pdf, args.anonymous)
    except ImportError:
        parser.error("Use an environment with python-docx 1.x, pypdf and defusedxml or check manually.")
    except Exception:
        parser.error("Incomplete inspection. Check file formats, access and reader versions.")
    print(json.dumps(report, indent=2))
    return int(bool(report["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
