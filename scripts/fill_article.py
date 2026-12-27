#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Kasidet Watthanaphonphairot
# SPDX-License-Identifier: Apache-2.0
"""Create an English or bilingual Word article. Requires python-docx 1.x, Pillow for figures.

Run from the skill root with a new output path.
python3 scripts/fill_article.py ../work/article.json ../work/draft.docx
See references/course-template.md for the manuscript fields.
"""
import argparse
from copy import deepcopy
from io import BytesIO
from ipaddress import ip_address
import json
from math import isfinite
from pathlib import Path
import re
from urllib.parse import urlsplit

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.shared import Pt, Mm
    from docx.table import Table
except ImportError:
    if __name__ != "__main__":
        raise
    # Keep CLI help available even before the Word dependencies are installed.
    Document = None
else:
    ALIGN = {"left": Align.LEFT, "center": Align.CENTER, "right": Align.RIGHT}

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "article-template.docx"
CONTENT_WIDTH_MM = 170
MAX_FIGURE_HEIGHT_MM = 210
MAX_FIGURE_PIXELS = 25_000_000
MAX_CORE_PROPERTY_LENGTH = 255
LATIN = {"Title": 15, "English Title": 12, "Byline": 11, "Heading 1": 11, "Heading 2": 10.5,
         "Article Reference": 9, "Data Label": 9, "Data Value": 9.5, "Table Note": 9}
THAI_FIELDS = {"title_th", "abstract_th", "keywords_th"}


class ManuscriptError(ValueError):
    """A validation message safe to show without quoting source data."""


def require(ok, message):
    if not ok:
        raise ManuscriptError(message)


def line(value):
    require(isinstance(value, str) and value.replace("\u200b", "").strip()
            and not re.search(r"[\x00-\x08\x0a-\x1f\x7f-\x9f\u2028\u2029]", value),
            "Expected a non-empty single paragraph")
    return value.strip()


def remove(element):
    element.getparent().remove(element)


def write(p, value, label=None):
    p.clear()
    if label:
        run = p.add_run(label + "  ")
        run.bold = run.font.cs_bold = True
        if label.isascii():
            run.font.name, run.font.size = "Times New Roman", Pt(10)
    # Mixed Thai and Latin strings need different point sizes in Word.
    for part in re.findall(r"[\u0e00-\u0e7f]+|[^\u0e00-\u0e7f]+", value):
        run = p.add_run(part)
        if not re.search("[\u0e00-\u0e7f]", part):
            run.font.name = "Times New Roman"
            run.font.size = Pt(LATIN.get(p.style.name, 10))


def paragraphs(anchor, values, before_exhibits=False):
    require(isinstance(values, list), "Body sections use arrays of paragraphs")
    for i, item in enumerate(values):
        subhead = isinstance(item, dict)
        require(not subhead or (set(item) == {"heading"} and i + 1 < len(values)
                                and isinstance(values[i + 1], str)),
                "Each heading needs a following paragraph")
        value = line(item["heading"] if subhead else item)
        p = anchor.insert_paragraph_before(style="Heading 2" if subhead else "Normal")
        # A stranded line can push the entire continuous section to the next page in Writer.
        if before_exhibits and not subhead:
            p.paragraph_format.widow_control = False
        write(p, value)
    remove(anchor._p)


def source_url(url):
    """Conservative syntax checks for public references. Never fetch or resolve."""
    message = "Invalid source URL"
    require(line(url) == url and not re.search(r'[\s\\<>"{}|^]|%(?![a-fA-F0-9]{2})', url),
            message)
    parsed = urlsplit(url)
    host = parsed.hostname
    require(parsed.scheme in ("http", "https") and host and parsed.username is None
            and not parsed.netloc.endswith(":") and parsed.port != 0, message)
    if "[" in parsed.netloc:
        require(re.fullmatch(r"\[[a-fA-F0-9:.]+\](?::[0-9]+)?", parsed.netloc)
                and ip_address(host).version == 6, message)
    elif re.fullmatch(r"[0-9.]+", host):
        ip_address(host)
    else:
        domain = host.rstrip(".").encode("idna").decode("ascii")
        require(len(domain) <= 253 and not host.endswith("..") and all(
            re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?", part)
            for part in domain.split(".")), message)
    return parsed


def bibliography(doc, anchor, entries):
    for n, item in enumerate(entries, 1):
        require(isinstance(item, dict) and not item.keys() - {"text", "url"},
                f"Reference [{n}] needs text and an optional url")
        p = anchor.insert_paragraph_before(style="Article Reference")
        # Keep each entry intact as the last two columns rebalance.
        p.paragraph_format.keep_together = True
        write(p, f"[{n}]\t" + line(item["text"]))
        if item.get("url") is not None:
            url = item["url"]
            parsed = source_url(url)
            rel = doc.part.relate_to(url, RT.HYPERLINK, is_external=True)
            tag = OxmlElement("w:hyperlink")
            tag.set(qn("r:id"), rel)
            run = p.add_run("  " + ("DOI " + parsed.path.lstrip("/")
                                    if parsed.hostname == "doi.org" else "Online"))
            run.font.name = "Times New Roman"
            run.font.size = Pt(9)
            run.font.underline = True
            tag.append(run._r)
            p._p.append(tag)
    remove(anchor._p)


def results_table(table, data):
    require(isinstance(data, dict)
            and not data.keys() - {"headers", "rows", "align", "widths", "caption", "note"},
            "Unknown table field")
    labels = data["headers"]
    rows = data["rows"]
    require(isinstance(labels, list) and labels and all(isinstance(v, str) and v.strip()
            for v in labels) and isinstance(rows, list) and rows,
            "Supply headers and at least one row")
    count = len(labels)
    align = data.get("align", ["left"] + ["right"] * (count - 1))
    weights = data.get("widths", [1] * count)
    require(isinstance(align, list) and isinstance(weights, list)
            and len(align) == len(weights) == count
            and all(type(v) in (int, float) and isfinite(v) and v > 0 for v in weights)
            and isfinite(sum(weights)) and all(isinstance(v, str) and v in ALIGN for v in align),
            "Invalid table options")
    require(all(isinstance(row, list) and len(row) == count for row in rows),
            "The table must be rectangular")
    # Reuse prototype cells for their padding, header flags and alignment.
    while len(table.columns) < count:
        table.add_column(Mm(15))
    while len(table.columns) > count:
        for row in table.rows:
            remove(row._tr.tc_lst[-1])
        remove(table._tbl.tblGrid.gridCol_lst[-1])
    while len(table.rows) < len(rows) + 1:
        table._tbl.append(deepcopy(table.rows[-1]._tr))
    while len(table.rows) > len(rows) + 1:
        remove(table.rows[-1]._tr)
    for col, weight in zip(table.columns, weights):
        col.width = Mm(CONTENT_WIDTH_MM * (weight / sum(weights)))
    for i, values in enumerate([labels] + rows):
        for j, (cell, text) in enumerate(zip(table.rows[i].cells, values)):
            cell.width = table.columns[j].width
            cell.vertical_alignment = 1
            p = cell.paragraphs[0]
            p.style = "Data Label" if i == 0 else "Data Value"
            p.alignment = ALIGN[align[j]]
            p.paragraph_format.keep_with_next = i == 0
            require(type(text) in (int, float, str)
                    and (not isinstance(text, float) or isfinite(text)), "Expected a cell value")
            write(p, str(text))


def clean_picture(base, name, width):
    """Embed pixels only, from an authorized local folder, at a printable size."""
    try:
        from PIL import Image, ImageOps
    except ImportError as exc:
        raise ManuscriptError("Pillow is required for figures") from exc
    require(base is not None, "Set image_dir to the manuscript folder")
    root = Path(base).resolve(strict=True)
    path = Path(line(name))
    require(not path.anchor and not re.search(r"[:\\]", name) and ".." not in path.parts
            and path.suffix.lower() in (".jpg", ".jpeg", ".png"), "Use a relative PNG/JPEG path")
    target = root
    for part in path.parts:
        target /= part
        require(not target.is_symlink() and not getattr(target, "is_junction", lambda: False)(),
                "No linked image paths")
    require(root in target.resolve().parents and target.is_file(), "Missing or non-local image")
    require(type(width) in (int, float) and 0 < width <= CONTENT_WIDTH_MM and Mm(width) > 0,
            "Use a figure width up to 170 mm")
    try:
        with Image.open(target, formats=("PNG", "JPEG")) as src:
            require(src.width * src.height <= MAX_FIGURE_PIXELS and getattr(src, "n_frames", 1) == 1,
                    "Use a still image up to 25 megapixels")
            rgba = ImageOps.exif_transpose(src).convert("RGBA")
    except (Image.DecompressionBombError, OSError, SyntaxError) as exc:
        raise ManuscriptError("Unreadable or oversized PNG/JPEG") from exc
    require(width * rgba.height / rgba.width <= MAX_FIGURE_HEIGHT_MM, "Reduce width to keep height within 210 mm")
    image = Image.new("RGB", rgba.size, "white")
    image.paste(rgba, mask=rgba.getchannel("A"))
    stream = BytesIO()
    image.save(stream, "PNG")
    stream.seek(0)
    return stream


def exhibits(doc, slots, data, image_dir, labels):
    require("tables" not in data or "table" not in data, "Choose table or tables")
    tables = data.get("tables", [] if data.get("table") is None else [data["table"]])
    figures = data.get("figures", [])
    require(isinstance(tables, list) and isinstance(figures, list), "Use arrays for tables and figures")
    anchor = slots["caption"]
    prototype = doc.tables[0]._tbl
    for n, item in enumerate(tables, 1):
        require(isinstance(item, dict), "Expected a table object")
        label = labels["table"]
        write(anchor.insert_paragraph_before(style="Caption"), line(item["caption"]), f"{label} {n}")
        tbl = deepcopy(prototype)
        anchor._p.addprevious(tbl)
        results_table(Table(tbl, doc), item)
        if item.get("note"):
            write(anchor.insert_paragraph_before(style="Table Note"), line(item["note"]))
    for n, item in enumerate(figures, 1):
        require(isinstance(item, dict) and not item.keys() - {"caption", "alt", "path", "width_mm"},
                "Expected a figure with path, caption, alt and optional width_mm")
        caption, alt = line(item["caption"]), line(item["alt"])
        width = item.get("width_mm", 145)
        picture = clean_picture(image_dir, item["path"], width)
        p = anchor.insert_paragraph_before(style="Normal")
        p.alignment = Align.CENTER
        p.paragraph_format.first_line_indent = Mm(0)
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.keep_with_next = True
        shape = p.add_run().add_picture(picture, width=Mm(width))
        shape._inline.docPr.set("descr", alt)
        label = labels["figure"]
        p = anchor.insert_paragraph_before(style="Figure Caption")
        p.paragraph_format.keep_together = True
        write(p, caption, f"{label} {n}")
    if not tables and not figures:
        for sep in (anchor._p.getprevious(), slots["table_note"]._p.getnext()):
            require(sep.xpath("./w:pPr/w:sectPr"), "Table section boundary missing")
            remove(sep)
    for el in (anchor._p, prototype, slots["table_note"]._p):
        remove(el)


def wrap_thai(doc, terms):
    """Add discretionary line breaks for readers without Thai word breaking."""
    try:
        from pythainlp.corpus.common import thai_words
        from pythainlp.tokenize import word_tokenize
        from pythainlp.util import Trie
    except ImportError as exc:
        raise ManuscriptError("Install PyThaiNLP or omit --thai-wrap") from exc

    dictionary = Trie(set(thai_words()) | set(terms))

    def split(match):
        tokens = word_tokenize(match.group(), engine="newmm", custom_dict=dictionary)
        require("".join(tokens) == match.group(), "Thai text changed during tokenization")
        return "\u200b".join(tokens)

    for p in doc.paragraphs:
        if p.style.name in ("Normal", "Thai Abstract", "Article Reference", "Table Note"):
            for item in p._p.xpath("./w:r/w:t"):
                item.text = re.sub(r"[\u0e01-\u0e4e]+", split, item.text or "")


def render(data, thai_wrap=False, *, image_dir=None):
    doc = Document(TEMPLATE)
    require(isinstance(data, dict), "Expected a JSON object")
    slots = {b.get(qn("w:name"))[4:]: p for p in doc.paragraphs
             for b in p._p.xpath("./w:bookmarkStart")
             if b.get(qn("w:name"), "").startswith("Cap_")}
    allowed = (slots.keys() - {"ref_extra", "caption", "table_note"}) | {
        "table", "tables", "figures", "body_language"}
    require(not data.keys() - allowed, "Unknown manuscript field. Check the JSON key names.")
    bilingual = bool(THAI_FIELDS.intersection(data))
    require(not bilingual or THAI_FIELDS.issubset(data),
            "For bilingual drafts, supply title_th, abstract_th and keywords_th together.")
    # Preserve the layout of existing complete bilingual manuscripts.
    language = data.get("body_language", "th" if bilingual else "en")
    require(language in ("en", "th"), "body_language must be th or en")
    require(language != "th" or bilingual, "Thai headings require bilingual front matter.")
    labels = {"abstract_en": "Abstract", "keywords_en": "Keywords",
              "table": "Table", "figure": "Figure"}
    if bilingual or thai_wrap:
        locale = json.loads(TEMPLATE.with_name("locale-th.json").read_text(encoding="utf-8"))
        labels.update(abstract_th=locale["abstract"], keywords_th=locale["keywords"])
        if language == "th":
            labels.update(table=locale["table"], figure=locale["figure"])
            slots["title_en"]._p.addprevious(slots["title_th"]._p)
            for key in ("abstract_th", "keywords_th"):
                slots["abstract_en"]._p.addprevious(slots[key]._p)
            slots["title_th"].style, slots["title_en"].style = "Title", "English Title"
            headings = [p for p in doc.paragraphs if p.style.name == "Heading 1"]
            for p, title in zip(headings, locale["headings"], strict=True):
                write(p, title)
    for name in ("title_th", "title_en", "authors", "affiliation",
                 "abstract_th", "keywords_th", "abstract_en", "keywords_en"):
        value = data.get(name)
        if (name in THAI_FIELDS and not bilingual) or (
                name in ("authors", "affiliation") and value in (None, "")):
            remove(slots[name]._p)
            continue
        if name.startswith("keywords"):
            require(isinstance(value, list) and value, "Missing keywords")
            value = ", ".join(line(v) for v in value)
        write(slots[name], line(value), labels.get(name))
    wide = bool(data.get("table") or data.get("tables") or data.get("figures"))
    for key in ("intro", "methods", "results", "discussion", "results_after"):
        require(data.get(key) or key == "results_after", f"Missing section: {key}")
        paragraphs(slots[key], data.get(key, []), wide and key in ("intro", "methods", "results"))
    exhibits(doc, slots, data, image_dir, labels)
    entries = data["references"]
    require(isinstance(entries, list) and entries, "Missing verified sources")
    # Walk paragraphs in document order, including cells in the results table.
    citations = []
    for p in doc.element.body.xpath(".//w:p"):
        if p in (slots["references"]._p, slots["ref_extra"]._p):
            continue
        text = "".join(p.xpath(".//w:t/text()"))
        # A bracket immediately after an ASCII identifier denotes indexing, not a source.
        text = re.sub(r"(?<=[A-Za-z0-9_])(?:\[[0-9]+\])+", "", text)
        for marker in re.findall(r"\[([\d\s,;:–—−./+-]+)\]", text):
            require(re.fullmatch(r"[1-9][0-9]*", marker),
                    "Use one number per citation, e.g. [1], [2]")
            citations.append(int(marker))
    require(list(dict.fromkeys(citations)) == list(range(1, len(entries) + 1)),
            "Cite each reference in order of first mention using [1], [2], ...")
    bibliography(doc, slots["references"], entries)
    remove(slots["ref_extra"]._p)
    if thai_wrap:
        wrap_thai(doc, locale["wrap_terms"])
    # Core string properties have a 255-character limit. Keep full text in the body.
    title, byline = data["title_" + language], data.get("authors") or ""
    doc.core_properties.title = title if len(title) <= MAX_CORE_PROPERTY_LENGTH else ""
    doc.core_properties.author = byline if len(byline) <= MAX_CORE_PROPERTY_LENGTH else ""
    doc.core_properties.subject = "Capstone article draft"
    result = BytesIO()
    doc.save(result)
    return result.getvalue()


def unique_fields(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Repeated JSON field")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--thai-wrap", action="store_true",
                        help="Use PyThaiNLP to add optional Thai line breaks to this copy")
    args = parser.parse_args()
    if Document is None:
        parser.error("Install python-docx 1.x and its dependencies in the active Python environment.")
    if args.output.suffix.lower() != ".docx":
        parser.error("Choose a new .docx path")
    try:
        require(args.input.is_file() and not args.input.is_symlink(), "Use a local JSON file")
        content = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        document = render(content, thai_wrap=args.thai_wrap, image_dir=args.input.parent)
        with args.output.open("xb") as f:
            f.write(document)
    except FileExistsError:
        parser.error("Output already exists. Choose a new filename.")
    except ManuscriptError as exc:
        parser.error(str(exc))
    except json.JSONDecodeError as exc:
        parser.error(f"Invalid JSON at line {exc.lineno}, column {exc.colno}.")
    except (KeyError, TypeError, ValueError, OSError, OverflowError):
        parser.error("Check the file paths, required fields, URLs, and table or image data.")
    print("Created Word draft.")
