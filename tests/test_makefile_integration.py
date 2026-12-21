import csv
import shutil
import subprocess
import tempfile
import unittest
import json
import re
from collections import Counter
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit


REPO_ROOT = Path(__file__).resolve().parents[1]
requires_robot = unittest.skipUnless(shutil.which("robot"), "robot not on PATH")


def robot_version() -> tuple[int, ...]:
    """The installed ROBOT's version, or () if it cannot be read."""
    try:
        proc = subprocess.run(["robot", "--version"], text=True, capture_output=True)
    except FileNotFoundError:
        return ()
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", proc.stdout + proc.stderr)
    return tuple(int(part) for part in match.groups()) if match else ()


def release_chain_overrides() -> list[str]:
    """Make variables that let the ODK release chain run on ROBOT before 1.9.8.

    `--clean-obo` (OBO_FORMAT_OPTIONS) and `reduce --include-subproperties`
    (REDUCE_OPTIONS) are new in 1.9.8; .github/actions/setup-robot/action.yml
    pins 1.9.7, the ODK image has 1.9.8. Neither option affects prefixes or
    cross-references. A version that cannot be read gets the overrides, which
    work on either.
    """
    if robot_version() >= (1, 9, 8):
        return []
    return ["OBO_FORMAT_OPTIONS=", "REDUCE_OPTIONS="]


RDF_NS = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
IRI_ATTRIBUTES = tuple(f"{{{RDF_NS}}}{name}" for name in ("about", "resource", "datatype"))
# The only schemes the build emits. Checked on the component and the releases.
# Widen this if the build legitimately starts emitting another scheme (a urn: or
# doi: xref, say); a value reported with such a scheme is not by itself an error.
ALLOWED_SCHEMES = frozenset({"http", "https"})
# The component's xml:base. Once ROBOT has loaded the component, as in a release,
# a relative IRI has already been resolved against it: rdf:resource="NA" is
# written out as http://www.w3.org/2002/07/NA. Nothing real lives there but the
# OWL vocabulary itself: the owl# namespace and the bare OWL ontology IRI.
XML_BASE_DIR = "http://www.w3.org/2002/07/"
OWL_NS = "http://www.w3.org/2002/07/owl#"
OWL_ONTOLOGY_IRI = "http://www.w3.org/2002/07/owl"


def unresolved_iris(path: Path) -> Counter[str]:
    """IRI attributes in an RDF/XML file that are relative or use a scheme the
    build never emits, with counts.

    A bare `NA` (#44) or `Class` (#41) has no scheme at all. An unexpanded CURIE
    (`COMO:0000129`, #43) parses as scheme `como`, so a test for "has a scheme"
    alone does not see it.

    Reads the attribute text as written. An RDF parser would resolve each value
    against the file's xml:base, so `rdf:resource="NA"` would come back as
    http://www.w3.org/2002/07/NA and look valid. In a release, built from the
    loaded component, that resolution has already happened, so an IRI under
    XML_BASE_DIR outside the OWL namespace is reported too.

    XML_BASE_DIR is the component's base specifically. The release itself is
    written with xml:base http://purl.obolibrary.org/obo/bervo.owl, so a relative
    IRI typed by hand into bervo-edit.owl resolves under
    http://purl.obolibrary.org/obo/ and is not caught here.

    RDF/XML only. The OBO and JSON releases are covered because the Makefile
    converts them from the checked files (bervo.obo and bervo.json from
    bervo.owl, the -full ones from bervo-full.owl), not because they are read here.
    """
    found: Counter[str] = Counter()
    for element in ET.parse(path).iter():
        for attribute in IRI_ATTRIBUTES:
            value = element.get(attribute)
            if value is None:
                continue
            try:
                scheme = urlsplit(value).scheme
            except ValueError:  # e.g. "//bad[": report the value, not a traceback
                scheme = None
            if scheme not in ALLOWED_SCHEMES or (
                value.startswith(XML_BASE_DIR)
                and not value.startswith(OWL_NS)
                and value != OWL_ONTOLOGY_IRI
            ):
                found[value] += 1
    return found


class UnresolvedIriCheckTest(unittest.TestCase):
    def test_bare_values_and_curies_are_reported_and_iris_are_not(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.owl"
            path.write_text(
                f'''<?xml version="1.0"?>
<rdf:RDF xmlns:rdf="{RDF_NS}" xml:base="http://www.w3.org/2002/07/owl"
         xmlns:bervo="https://w3id.org/bervo/">
  <rdf:Description rdf:about="https://w3id.org/bervo/BERVO_0000001">
    <bervo:BERVO_Qualifier rdf:resource="NA"/>
    <bervo:BERVO_Context rdf:resource="NA"/>
    <bervo:xref rdf:resource="Class"/>
    <bervo:xref rdf:resource="COMO:0000129"/>
    <bervo:BERVO_Measured_in rdf:resource="http://www.w3.org/2002/07/Water%20flux"/>
    <bervo:BERVO_Attribute rdf:resource="https://w3id.org/bervo/BERVO_8000001"/>
    <rdf:type rdf:resource="http://www.w3.org/2002/07/owl#Class"/>
    <bervo:conformsTo rdf:resource="http://www.w3.org/2002/07/owl"/>
    <bervo:xref rdf:resource="//bad["/>
    <bervo:BERVO_has_unit>NA</bervo:BERVO_has_unit>
  </rdf:Description>
</rdf:RDF>
''',
                encoding="utf-8",
            )
            self.assertEqual(
                unresolved_iris(path),
                {
                    "NA": 2,
                    "Class": 1,
                    "COMO:0000129": 1,
                    "http://www.w3.org/2002/07/Water%20flux": 1,
                    "//bad[": 1,
                },
            )


class MakefileIntegrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tempdir = tempfile.TemporaryDirectory()
        cls.repo_copy = Path(cls.tempdir.name) / "bervo"
        shutil.copytree(
            REPO_ROOT,
            cls.repo_copy,
            ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"),
        )
        cls.ontology_dir = cls.repo_copy / "src" / "ontology"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.tempdir.cleanup()

    def run_make(self, *targets: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["make", *targets],
            cwd=self.ontology_dir,
            text=True,
            capture_output=True,
            check=True,
        )

    @requires_robot
    def test_committed_component_matches_fresh_build(self) -> None:
        component = self.ontology_dir / "components" / "bervo-src.owl"
        component.unlink(missing_ok=True)
        self.run_make("components/bervo-src.owl")

        # A CSV edit committed without rebuilding leaves the component stale, and
        # nothing else catches that: the ODK lanes merge the committed component
        # as-is when make judges it current and regenerate it in place when they
        # do not, so neither compares committed bytes against a fresh build (a
        # stale component would be reasoned over and carried into release
        # artefacts). Runs in both CI lanes: template-qc.yml (ROBOT 1.9.7,
        # pinned in .github/actions/setup-robot/action.yml) and qc.yml's
        # integration_test (ROBOT 1.9.8 in the ODK image). Both produce
        # byte-identical output for this template. If a future ROBOT changes
        # the serialisation this fails as "stale" when nothing in the CSV
        # moved -- check `robot --version` first.
        committed = REPO_ROOT / "src" / "ontology" / "components" / "bervo-src.owl"
        self.assertEqual(
            component.read_bytes(),
            committed.read_bytes(),
            "src/ontology/components/bervo-src.owl is out of date; run `just build` and commit it",
        )

    @requires_robot
    def test_component_build_recreates_generated_component(self) -> None:
        component = self.ontology_dir / "components" / "bervo-src.owl"
        component.unlink(missing_ok=True)

        self.run_make("components/bervo-src.owl")

        self.assertTrue(component.exists(), "make should regenerate bervo-src.owl")
        self.assertGreater(component.stat().st_size, 0, "generated component should not be empty")
        # Every IRI ROBOT emits must be an http(s) IRI. A bare value in an
        # IRI-valued column (`NA`, #44) or a value in the wrong column (`Class`,
        # #41) comes out as a relative IRI, and an undeclared CURIE prefix (#43)
        # as a CURIE; the validator can catch only one known case at a time.
        self.assertEqual(unresolved_iris(component), {})

    @requires_robot
    def test_part_of_report_finds_every_part_ofs_filler(self) -> None:
        """The query returns nothing, without failing, if its BFO IRI is wrong (issue #201)."""
        self.run_make("components/bervo-src.owl")
        report = Path(self.tempdir.name) / "part-of-pairs.tsv"
        subprocess.run(
            [
                "robot", "query",
                "-i", str(self.ontology_dir / "components" / "bervo-src.owl"),
                "-q", str(self.repo_copy / "src" / "sparql" / "part-of-pairs.sparql"),
                str(report),
            ],
            text=True,
            capture_output=True,
            check=True,
        )

        with (self.ontology_dir / "bervo-src.csv").open(encoding="utf-8", newline="") as handle:
            header, _template, *rows = csv.reader(handle)
        column = header.index("part_ofs")
        fillers = sum(len(row[column].split("|")) for row in rows if row[column])

        lines = report.read_text(encoding="utf-8").splitlines()[1:]
        self.assertEqual(len(lines), fillers)
        self.assertTrue(
            any("BERVO_0001117>" in line and "BERVO_0001119>" in line for line in lines),
            "Root turgor water potential should be part of Root total water potential",
        )

    @requires_robot
    def test_has_part_report_finds_every_has_parts_filler(self) -> None:
        """The query returns nothing, without failing, if its BFO IRI is wrong (issue #60)."""
        self.run_make("components/bervo-src.owl")
        report = Path(self.tempdir.name) / "has-part-pairs.tsv"
        subprocess.run(
            [
                "robot", "query",
                "-i", str(self.ontology_dir / "components" / "bervo-src.owl"),
                "-q", str(self.repo_copy / "src" / "sparql" / "has-part-pairs.sparql"),
                str(report),
            ],
            text=True,
            capture_output=True,
            check=True,
        )

        with (self.ontology_dir / "bervo-src.csv").open(encoding="utf-8", newline="") as handle:
            header, _template, *rows = csv.reader(handle)
        column = header.index("has_parts")
        fillers = sum(len(row[column].split("|")) for row in rows if row[column])

        lines = report.read_text(encoding="utf-8").splitlines()[1:]
        self.assertEqual(len(lines), fillers)
        self.assertTrue(
            any("BERVO_8000165>" in line and "BERVO_8000167>" in line for line in lines),
            "Urea should have part Nitrogen",
        )

    def test_export_google_sheet_copies_repo_tracked_template(self) -> None:
        template = self.ontology_dir / "bervo-src.csv"
        export_path = self.ontology_dir / "tmp" / "bervo-src-for-google-sheet.csv"
        export_path.unlink(missing_ok=True)

        result = self.run_make("export-google-sheet")

        self.assertIn("Wrote tmp/bervo-src-for-google-sheet.csv", result.stdout)
        self.assertEqual(template.read_bytes(), export_path.read_bytes())

    def test_browser_data_generation_creates_json_snapshot(self) -> None:
        browser_data = self.repo_copy / "docs" / "assets" / "data" / "bervo-browser.json"
        browser_data.unlink(missing_ok=True)

        self.run_make("browser_data")

        self.assertTrue(browser_data.exists(), "make should generate the browser data snapshot")
        payload = json.loads(browser_data.read_text(encoding="utf-8"))
        self.assertIn("entries", payload)
        self.assertGreater(len(payload["entries"]), 0)
        self.assertEqual(payload["entries"][0]["id"], "BERVO:0000000")
        self.assertIn("bioportal_term_url", payload["entries"][0])
        self.assertIn("conceptid=https%3A%2F%2Fw3id.org%2Fbervo%2FBERVO_0000000", payload["entries"][0]["bioportal_term_url"])

    @requires_robot
    def test_obo_release_keeps_underscored_odm2_xrefs_whole(self) -> None:
        # Issue #131: the OBO writer split these at an underscore. The
        # Cyanobacteria value was never split and must stay whole too.
        odm2 = [
            "variablename/radiationIncomingUV_A",
            "variablename/radiationIncomingUV_B",
            "variablename/sigma_t",
            "speciation/C10H6_CH3_2",
            "speciation/C10H5_CH3_3",
            "speciation/C10H4_CH3_4",
            "speciation/C6H4_CH3_2",
            "variablename/blue_GreenAlgae_Cyanobacteria_Phycocyanin",
        ]
        xrefs = "\n".join(
            f'        <oboInOwl:hasDbXref rdf:resource="http://vocabulary.odm2.org/{v}"/>'
            for v in odm2
        )
        owl = self.ontology_dir / "bervo.owl"
        obo = self.ontology_dir / "bervo.obo"
        for path in (owl, obo):
            self.addCleanup(path.unlink, missing_ok=True)
        owl.write_text(
            f"""<?xml version="1.0"?>
<rdf:RDF xmlns:owl="http://www.w3.org/2002/07/owl#"
     xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
     xmlns:oboInOwl="http://www.geneontology.org/formats/oboInOwl#">
    <owl:Ontology rdf:about="http://purl.obolibrary.org/obo/bervo.owl"/>
    <owl:AnnotationProperty rdf:about="http://www.geneontology.org/formats/oboInOwl#hasDbXref"/>
    <owl:Class rdf:about="https://w3id.org/bervo/BERVO_0000001">
{xrefs}
        <oboInOwl:hasDbXref rdf:resource="http://purl.obolibrary.org/obo/CHEBI_17045"/>
    </owl:Class>
</rdf:RDF>
""",
            encoding="utf-8",
        )
        obo.unlink(missing_ok=True)

        # -o: use the fixture as is rather than rebuilding it from bervo-full.owl.
        # OBO_FORMAT_OPTIONS is cleared because --clean-obo needs ROBOT 1.9.8.
        self.run_make("-o", "bervo.owl", "bervo.obo", "OBO_FORMAT_OPTIONS=")

        lines = set(obo.read_text(encoding="utf-8").splitlines())
        for v in odm2:
            self.assertIn(f"xref: http://vocabulary.odm2.org/{v}", lines)
        self.assertIn("xref: CHEBI:17045", lines)

    @requires_robot
    def test_release_chain_output(self) -> None:
        # Builds the real release chain once from bervo-edit.owl and the
        # component and checks its output: OBO IDs written as BERVO: (#137), the
        # #131 and #129 xref fixes end to end, no unresolved IRIs (#41, #43,
        # #44), and no BERVO term declared as an individual.
        built = [self.ontology_dir / name for name in ("bervo.owl", "bervo-full.owl", "bervo.obo")]
        for path in built:
            path.unlink(missing_ok=True)
            self.addCleanup(path.unlink, missing_ok=True)

        self.run_make("bervo.obo", "IMP=false", "PAT=false", "MIR=false", *release_chain_overrides())

        # The OBO writer ends idspace lines with a space; compare stripped lines.
        lines = [line.rstrip() for line in (self.ontology_dir / "bervo.obo").read_text(encoding="utf-8").splitlines()]
        line_set = set(lines)
        # assertIn would print all ~40,000 lines on a miss, so name the line instead.
        for expected in (
            "idspace: BERVO https://w3id.org/bervo/BERVO_",
            "id: BERVO:0000001",
            "id: BERVO:involves_chemicals",
            # Issue #131, end to end.
            "xref: http://vocabulary.odm2.org/variablename/sigma_t",
            # Issue #201: the restriction from bervo-src.csv.
            "relationship: BFO:0000050 BERVO:0001117 ! part of Root total water potential",
            # Issue #60: the has_parts restriction from bervo-src.csv.
            "relationship: BFO:0000051 BERVO:8000167 ! has part Nitrogen",
        ):
            self.assertTrue(expected in line_set, f"bervo.obo has no line {expected!r}")

        # Stanza-scoped typedef checks so transitivity and inverse_of are pinned to each property.
        stanzas: dict[str, set[str]] = {}
        current_id: str | None = None
        for line in lines:
            if not line:
                current_id = None
            elif line.startswith("id: "):
                current_id = line[4:]
                stanzas[current_id] = {line}
            elif current_id is not None:
                stanzas[current_id].add(line)
        self.assertIn("BFO:0000050", stanzas)
        self.assertIn("is_transitive: true", stanzas["BFO:0000050"])
        self.assertIn("inverse_of: BFO:0000051 ! has part", stanzas["BFO:0000050"])
        self.assertIn("BFO:0000051", stanzas)
        self.assertIn("is_transitive: true", stanzas["BFO:0000051"])
        self.assertTrue(
            any(line.startswith("property_value: BERVO:has_unit ") for line in lines),
            "bervo.obo has no BERVO:has_unit property values",
        )
        self.assertEqual([line for line in lines if "bervo:BERVO_" in line][:5], [])

        # Issue #129: COMO xrefs are absolute IRIs in the OWL release and
        # contract back to CURIEs in the OBO release.
        self.assertTrue("xref: COMO:0000129" in line_set, "bervo.obo has no line 'xref: COMO:0000129'")
        owl = (self.ontology_dir / "bervo.owl").read_text(encoding="utf-8")
        self.assertTrue(
            'rdf:resource="http://purl.obolibrary.org/obo/COMO_0000129"' in owl,
            "bervo.owl has no absolute IRI for COMO:0000129",
        )
        # Covers the COMO case above and every other unresolved IRI, in the
        # files people download rather than only the component.
        #
        # No BERVO term is an individual. bervo-edit.owl once declared 1,630
        # NamedIndividuals: uncurated residue of an old import, which put that
        # many phantom individuals into every release (#164 review). Punning a
        # class as an individual is legal OWL 2 DL; these carried no information.
        # Only BERVO IRIs are checked, so an import that brings individuals is
        # fine. If BERVO ever models a term as an individual on purpose, this is
        # a hygiene check to narrow or drop, not a correctness one.
        for name in ("bervo.owl", "bervo-full.owl"):
            path = self.ontology_dir / name
            self.assertEqual(unresolved_iris(path), {}, name)
            individuals = re.findall(
                r'<owl:NamedIndividual rdf:about="https://w3id\.org/bervo/[^"]*"',
                path.read_text(encoding="utf-8"),
            )
            self.assertEqual(individuals[:5], [], name)

    def test_legacy_sheet_export_alias_matches_template(self) -> None:
        template = self.ontology_dir / "bervo-src.csv"
        legacy_export = self.ontology_dir / "bervo_for_sheet.csv"
        legacy_export.unlink(missing_ok=True)

        self.run_make("bervo_for_sheet.csv")

        self.assertEqual(template.read_bytes(), legacy_export.read_bytes())

    @requires_robot
    def test_remove_old_input_cleans_generated_outputs_only(self) -> None:
        template = self.ontology_dir / "bervo-src.csv"
        component = self.ontology_dir / "components" / "bervo-src.owl"
        sheet_snapshot = self.ontology_dir / "tmp" / "bervo-src-google-sheet.csv"
        sheet_export = self.ontology_dir / "tmp" / "bervo-src-for-google-sheet.csv"
        legacy_export = self.ontology_dir / "bervo_for_sheet.csv"

        self.run_make("components/bervo-src.owl")
        self.run_make("export-google-sheet")
        sheet_snapshot.write_bytes(template.read_bytes())
        self.run_make("bervo_for_sheet.csv")

        self.run_make("remove-old-input")

        self.assertTrue(template.exists(), "remove-old-input must not remove the tracked template")
        self.assertFalse(component.exists(), "remove-old-input should remove the generated component")
        self.assertFalse(sheet_snapshot.exists(), "remove-old-input should remove the cached sheet snapshot")
        self.assertFalse(sheet_export.exists(), "remove-old-input should remove the sheet export")
        self.assertFalse(legacy_export.exists(), "remove-old-input should remove the legacy export alias")


if __name__ == "__main__":
    unittest.main()
