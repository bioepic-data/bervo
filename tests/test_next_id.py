"""Tests for src/scripts/next_id.py and retired-ID handling (issue #103)."""

from __future__ import annotations

import csv
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src" / "scripts"))

import next_id as nid  # noqa: E402
import validate_bervo_src as validator  # noqa: E402


class NextIdTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def write_csv(self, ids: list[str]) -> Path:
        path = self.tmp / "bervo-src.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["ID", "Label (description)", "Category", "Type"])
            writer.writerow(["ID", "LABEL", "SC %", "TYPE"])
            for i, term_id in enumerate(ids):
                writer.writerow([term_id, f"Term {i}", "", "Class"])
        return path

    def write_retired(self, entries: list[tuple[str, str, str]]) -> Path:
        path = self.tmp / "bervo-retired-ids.tsv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t")
            writer.writerow(["id", "date", "reason"])
            writer.writerows(entries)
        return path

    def test_default_skips_retired_tail_above_max(self):
        tpl = self.write_csv(["BERVO:8000000", "BERVO:8000002"])
        self.write_retired([
            ("BERVO:8000003", "2026-10-15", "Removed during review"),
            ("BERVO:8000004", "2026-10-15", "Removed during review"),
        ])
        self.assertEqual(nid.next_id(8, template=tpl), "BERVO:8000005")

    def test_default_without_retired_file_returns_max_plus_one(self):
        tpl = self.write_csv(["BERVO:0000000", "BERVO:0000005"])
        self.assertEqual(nid.next_id(0, template=tpl), "BERVO:0000006")

    def test_fill_returns_lowest_unused_non_retired_id(self):
        tpl = self.write_csv(["BERVO:8000000", "BERVO:8000003"])
        self.write_retired([("BERVO:8000001", "2026-10-15", "Historical gap")])
        self.assertEqual(nid.next_id(8, template=tpl, fill=True), "BERVO:8000002")

    def test_empty_block_starts_at_block_base(self):
        tpl = self.write_csv(["BERVO:0000000"])
        self.assertEqual(nid.next_id(9, template=tpl), "BERVO:9000000")
        self.assertEqual(nid.next_id(9, template=tpl, fill=True), "BERVO:9000000")

    def test_invalid_block_raises(self):
        tpl = self.write_csv(["BERVO:0000000"])
        with self.assertRaises(ValueError):
            nid.next_id(5, template=tpl)

    def test_cli_fill_flag(self):
        tpl = self.write_csv(["BERVO:9000000", "BERVO:9000002"])
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = nid.main(["9", "--fill", "--template", str(tpl)])
        self.assertEqual(rc, 0)
        self.assertEqual(buf.getvalue().strip(), "BERVO:9000001")

    def test_validator_rejects_retired_id(self):
        path = self.tmp / "bervo-src.csv"
        header = [
            "ID", "Label (description)", "Category", "Definition", "Type",
            "DbXrefs", "has_units", "qualifiers", "attributes", "measured_ins",
            "measurement_ofs", "contexts", "value_types", "Parents",
            "involves_chemicals", "obsolete", "replaced_by", "part_ofs",
        ]
        types = [
            "ID", "LABEL", "SC %", "A IAO:0000115", "TYPE",
            "AI oio:hasDbXref SPLIT=|", "A BERVO:has_unit SPLIT=|",
            "AI BERVO:Qualifier SPLIT=|", "AI BERVO:Attribute SPLIT=|",
            "AI BERVO:measured_in SPLIT=|", "AI BERVO:measurement_of SPLIT=|",
            "AI BERVO:Context SPLIT=|", "AI BERVO:has_value_type SPLIT=|",
            "SC % SPLIT=|", "C BERVO:involves_chemicals some % SPLIT=|",
            "AT owl:deprecated^^xsd:boolean", "AI IAO:0100001",
            "C BFO:0000050 some % SPLIT=|",
        ]
        with path.open("w", encoding="utf-8", newline="") as handle:
            w = csv.writer(handle)
            w.writerow(header)
            w.writerow(types)
            w.writerow(["BERVO:0000000", "Variable", "", "Root", "Class"] + [""] * 13)
            w.writerow(["BERVO:0000230", "Reused term", "Variable", "Def", "Class"] + [""] * 13)
        self.write_retired([("BERVO:0000230", "2026-10-15", "Removed in git history")])
        report = validator.validate(path)
        self.assertTrue(
            any("retired ID BERVO:0000230 must not be reused" in e for e in report.errors),
            report.errors,
        )

    def test_repo_retired_ids_invariants(self):
        lines = [
            line for line in nid.DEFAULT_RETIRED.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        ]
        self.assertEqual(lines[0].split("\t"), ["id", "date", "reason"])
        rows = [line.split("\t") for line in lines[1:]]
        ids = [r[0].strip() for r in rows]
        self.assertEqual(len(ids), len(set(ids)), "duplicate IDs in bervo-retired-ids.tsv")
        self.assertEqual(ids, sorted(ids), "bervo-retired-ids.tsv must be sorted by ID")
        for r in rows:
            self.assertEqual(len(r), 3, f"expected 3 columns: {r!r}")
            self.assertRegex(r[0].strip(), r"^BERVO:\d{7}$")
            self.assertTrue(r[2].strip(), f"empty reason for {r[0]}")
        retired = nid.load_retired_ids(nid.DEFAULT_RETIRED)
        self.assertGreaterEqual(len(retired), 60)
        with nid.DEFAULT_TEMPLATE.open(encoding="utf-8", newline="") as handle:
            live_ids = {r[0].strip() for r in list(csv.reader(handle))[2:] if r}
        self.assertEqual(set(retired) & live_ids, set())

    def test_explicit_missing_retired_path_raises(self):
        tpl = self.write_csv(["BERVO:0000000"])
        missing = self.tmp / "does-not-exist.tsv"
        with self.assertRaises(FileNotFoundError):
            nid.next_id(0, template=tpl, retired_path=missing)
        rc = validator.main([str(tpl), "--retired", str(missing)])
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
