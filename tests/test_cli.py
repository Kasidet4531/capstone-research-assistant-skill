# SPDX-FileCopyrightText: 2026 Kasidet Watthanaphonphairot
# SPDX-License-Identifier: Apache-2.0
"""Offline smoke tests. All manuscript data are synthetic."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unicodedata import lookup
from zipfile import ZipFile

from docx import Document
from docx.oxml.ns import qn
from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parents[1]


def article():
    return {
        "title_en": "Synthetic timing example",
        "abstract_en": "The simulated time was 12 ms.",
        "keywords_en": ["time", "units", "simulation"],
        "intro": ["Synthetic observation [1]."],
        "methods": ["Read the simulated clock."],
        "results": ["The simulated duration was 12 ms."],
        "discussion": ["No physical device was tested."],
        "references": [{"text": "Synthetic fixture specification."}],
    }


class LocalChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.source = self.work / "sample manuscript.json"
        self.word = self.work / "out.docx"
        self.pdf = self.work / "out.pdf"

    def invoke(self, script, *args, expected=0, without_site=False):
        self.assertIn(script, ("check_abstracts.py", "fill_article.py", "check_delivery.py"))
        env = {k: os.environ[k] for k in ("SYSTEMROOT", "WINDIR") if k in os.environ}
        env.update(HOME=str(self.work), TMPDIR=str(self.work), PYTHONUTF8="1")
        result = subprocess.run(
            [sys.executable, "-BS" if without_site else "-B", str(ROOT / "scripts" / script), *args],
            cwd=self.work, env=env, text=True, capture_output=True, timeout=30, check=False,
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if expected == 2 else result.stdout

    def build(self, **changes):
        self.source.write_text(json.dumps(dict(article(), **changes)), encoding="utf-8")
        self.invoke("fill_article.py", self.source, self.word)
        return Document(self.word)

    def test_units_and_read_only(self):
        for unit, code in [("ms", 0), ("s", 1)]:
            text = json.dumps(dict(article(), abstract_th="12 ms", abstract_en=f"Simulated 12 {unit}."))
            self.source.write_text(text, encoding="utf-8")
            self.invoke("check_abstracts.py", self.source, expected=code)
            self.assertEqual(self.source.read_text(encoding="utf-8"), text)

    def test_thai_digits_and_unit_alias(self):
        vocabulary = json.loads((ROOT / "assets" / "locale-th.json").read_text(encoding="utf-8"))
        value = lookup("THAI DIGIT ONE") + lookup("THAI DIGIT TWO")
        translated = value + " " + vocabulary["unit_names"]["ms"]
        self.source.write_text(json.dumps(dict(article(), abstract_th=translated)), encoding="utf-8")
        self.invoke("check_abstracts.py", self.source)

    def test_template_layout(self):
        path = ROOT / "assets" / "article-template.docx"
        doc = Document(path)
        self.assertEqual([int(s._sectPr.find(qn("w:cols")).get(qn("w:num")))
                          for s in doc.sections], [1, 2, 1, 2, 1])
        self.assertFalse(doc.core_properties.author)
        with ZipFile(path) as archive:
            for name in archive.namelist():
                self.assertTrue(name.endswith((".xml", ".rels")))
                self.assertNotIn(b'TargetMode="External"', archive.read(name))

    def test_word_help_without_dependencies(self):
        help_text = self.invoke("fill_article.py", "--help", without_site=True)
        self.assertIn("python3 scripts/fill_article.py ../work/article.json ../work/draft.docx",
                      help_text)

    def test_missing_word_dependency(self):
        self.source.write_text(json.dumps(article()), encoding="utf-8")
        error = self.invoke("fill_article.py", self.source, self.word, expected=2, without_site=True)
        self.assertIn("python-docx 1.x", error)
        self.assertNotIn(str(self.source), error)
        self.assertFalse(self.word.exists())

    def test_no_table_and_no_overwrite(self):
        doc = self.build()
        self.assertFalse(doc.tables)
        self.assertEqual(len(doc.sections), 3)
        saved = self.word.read_bytes()
        self.invoke("fill_article.py", self.source, self.word, expected=2)
        self.assertEqual(saved, self.word.read_bytes())

    def test_default_english_manuscript(self):
        doc = self.build()
        text = [p.text for p in doc.paragraphs]
        self.assertEqual(text[0], article()["title_en"])
        self.assertEqual(doc.core_properties.title, article()["title_en"])
        self.assertIn("1. Introduction", text)
        self.assertIn("References", text)
        self.assertFalse(any(p.style.name == "Thai Abstract" for p in doc.paragraphs))
        self.assertNotIn("[Optional Thai", doc.element.xml)

    def test_bilingual_front_matter(self):
        doc = self.build(title_th="T", abstract_th="12 ms", keywords_th=["ms"],
                         body_language="en")
        self.assertIn("T", [p.text for p in doc.paragraphs])
        self.assertIn("1. Introduction", [p.text for p in doc.paragraphs])
        self.assertTrue(any(p.style.name == "Thai Abstract" for p in doc.paragraphs))

    def test_translated_blocks_stay_together(self):
        doc = self.build(title_th="T", abstract_th="12 ms", keywords_th=["ms"],
                         body_language="th")
        styles = [p.style.name for p in doc.paragraphs]
        i = styles.index("Thai Abstract")
        self.assertEqual(styles[i:i+4], ["Thai Abstract", "Keywords", "English Abstract", "Keywords"])

    def test_incomplete_translation_rejected(self):
        self.source.write_text(json.dumps(dict(article(), abstract_th="12 ms")), encoding="utf-8")
        self.invoke("fill_article.py", self.source, self.word, expected=2)
        self.assertFalse(self.word.exists())

    def test_table_and_english_headings(self):
        table = {"caption": "Synthetic values", "headers": ["Case", "Duration (ms)"],
                 "rows": [["A", 12]]}
        doc = self.build(table=table, body_language="en")
        self.assertEqual(doc.tables[0].cell(1, 1).text, "12")
        self.assertIn("1. Introduction", [p.text for p in doc.paragraphs])
        self.assertFalse(doc.element.body.xpath(".//w:bookmarkStart"))

    def test_citation_order(self):
        self.source.write_text(json.dumps(dict(article(), intro=["Out of order [2]."])),
                               encoding="utf-8")
        self.invoke("fill_article.py", self.source, self.word, expected=2)
        self.assertFalse(self.word.exists())

    def test_blank_pdf_requires_review(self):
        self.build()
        writer = PdfWriter()
        writer.add_blank_page(width=595, height=842)
        writer.write(str(self.pdf))
        raw = self.invoke("check_delivery.py", self.word, self.pdf, "--anonymous", expected=1)
        report = json.loads(raw)
        self.assertEqual(report["issues"]["pages_without_body_text"], [1])
        self.assertTrue(report["visual_review_required"])

    def test_document_type_rejected(self):
        self.build()
        writer = PdfWriter()
        writer.add_blank_page(width=595, height=842)
        writer.write(str(self.pdf))
        modified = self.work / "declared.docx"
        with ZipFile(self.word) as src, ZipFile(modified, "w") as out:
            for name in src.namelist():
                content = src.read(name)
                if name == "word/document.xml":
                    pos = content.index(b"?>") + 2
                    content = content[:pos] + b"<!DOCTYPE w:document>" + content[pos:]
                out.writestr(name, content)
        self.invoke("check_delivery.py", modified, self.pdf, expected=2)


if __name__ == "__main__":
    unittest.main()
