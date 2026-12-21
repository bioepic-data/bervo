"""Tests for the BERVO template validator (``src/scripts/validate_bervo_src.py``)."""

import ast
import csv
import importlib.util
import re
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "src" / "scripts" / "validate_bervo_src.py"

_spec = importlib.util.spec_from_file_location("validate_bervo_src", SCRIPT)
validator = importlib.util.module_from_spec(_spec)
sys.modules["validate_bervo_src"] = validator
_spec.loader.exec_module(validator)


HEADER = [
    "ID", "Label (description)", "Category", "Definition", "Type",
    "has_units", "qualifiers", "attributes", "measured_ins",
    "measurement_ofs", "contexts", "value_types", "Parents", "DbXrefs",
    "involves_chemicals", "obsolete", "replaced_by", "part_ofs", "has_parts",
]
TYPE_ROW = [
    "ID", "LABEL", "SC %", "A IAO:0000115", "TYPE",
    "A BERVO:has_unit SPLIT=|", "AI BERVO:Qualifier SPLIT=|",
    "AI BERVO:Attribute SPLIT=|", "AI BERVO:measured_in SPLIT=|",
    "AI BERVO:measurement_of SPLIT=|", "AI BERVO:Context SPLIT=|",
    "AI BERVO:has_value_type SPLIT=|", "SC % SPLIT=|",
    "AI oio:hasDbXref SPLIT=|", "C BERVO:involves_chemicals some % SPLIT=|",
    "AT owl:deprecated^^xsd:boolean", "AI IAO:0100001",
    "C BFO:0000050 some % SPLIT=|", "C BFO:0000051 some % SPLIT=|",
]


def row(term_id, label, category="Variable", type_="Class", **cells):
    values = dict.fromkeys(HEADER, "")
    values.update(ID=term_id, **{"Label (description)": label, "Category": category, "Type": type_})
    values.update(cells)
    return [values[name] for name in HEADER]


ROOT = row("BERVO:0000000", "Variable", category="")


class ValidatorTestCase(unittest.TestCase):
    def write(self, rows, *, terminator="\r\n"):
        path = Path(self.tmp.name) / "bervo-src.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle, lineterminator=terminator).writerows([HEADER, TYPE_ROW, *rows])
        return path

    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)


class TestStructuralChecks(ValidatorTestCase):
    def test_clean_template_has_no_errors(self):
        report = validator.validate(self.write([ROOT, row("BERVO:0000001", "Soil carbon")]))
        self.assertEqual(report.errors, [])

    def test_duplicate_id_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon"), row("BERVO:0000001", "Soil nitrogen"),
        ]))
        self.assertTrue(any("duplicate ID BERVO:0000001" in e for e in report.errors), report.errors)

    def test_duplicate_label_is_case_insensitive(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon"), row("BERVO:0000002", "soil CARBON"),
        ]))
        self.assertEqual(len(report.errors), 1, report.errors)
        self.assertTrue(any("duplicate label" in e for e in report.errors), report.errors)

    def test_normalised_duplicate_label_is_an_error(self):
        """Whitespace, punctuation, and diacritic variants collide (#52)."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000504", "Dew point"),
            row("BERVO:8000554", "Dewpoint"),
            row("BERVO:0000001", "Soil-carbon"),
            row("BERVO:0000002", "Soil carbon"),
            row("BERVO:0000003", "Köppen climate class"),
            row("BERVO:0000004", "Koppen climate class"),
        ]))
        self.assertEqual(len(report.errors), 3, report.errors)
        self.assertTrue(
            any("normalised duplicate label 'Dewpoint' collides with 'Dew point'" in e for e in report.errors),
            report.errors,
        )
        self.assertTrue(
            any("normalised duplicate label 'Soil carbon' collides with 'Soil-carbon'" in e for e in report.errors),
            report.errors,
        )
        self.assertTrue(
            any("normalised duplicate label 'Koppen climate class' collides with 'Köppen climate class'" in e for e in report.errors),
            report.errors,
        )

    def test_unicode_letters_obsolete_prefix_and_punctuation_only_labels(self):
        """Greek letters stay distinct, obsolete prefix prevents collision, and empty norm_key is skipped."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:0000001", "α diversity"),
            row("BERVO:0000002", "β diversity"),
            row("BERVO:8000504", "obsolete Dew point", category="", obsolete="true"),
            row("BERVO:8000554", "Dewpoint"),
            row("BERVO:0000003", "---"),
            row("BERVO:0000004", "___"),
        ]))
        self.assertEqual(report.errors, [], report.errors)

    def test_malformed_id_is_an_error(self):
        report = validator.validate(self.write([ROOT, row("BERVO:123", "Short ID")]))
        self.assertTrue(any("neither a 7-digit" in e for e in report.errors), report.errors)

    def test_mnemonic_property_ids_are_accepted(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:has_unit", "has unit", category="", type_="owl:AnnotationProperty"),
        ]))
        self.assertEqual(report.errors, [])

    def test_missing_label_is_an_error(self):
        report = validator.validate(self.write([ROOT, row("BERVO:0000001", "")]))
        self.assertTrue(any("has no label" in e for e in report.errors), report.errors)

    def test_unrecognised_type_is_an_error(self):
        report = validator.validate(self.write([ROOT, row("BERVO:0000001", "Soil carbon", type_="Klass")]))
        self.assertTrue(any("unrecognised Type" in e for e in report.errors), report.errors)

    def test_empty_type_is_only_a_warning(self):
        report = validator.validate(self.write([ROOT, row("BERVO:0000001", "Soil carbon", type_="")]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("has no Type" in w for w in report.warnings), report.warnings)

    def test_id_outside_allocated_block_warns(self):
        report = validator.validate(self.write([ROOT, row("BERVO:5000001", "Odd block")]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("outside the allocated blocks" in w for w in report.warnings), report.warnings)


class TestReferentialIntegrity(ValidatorTestCase):
    def test_dangling_curie_reference_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", attributes="BERVO:8009999"),
        ]))
        self.assertTrue(any("references unknown term BERVO:8009999" in e for e in report.errors), report.errors)

    def test_resolvable_curie_reference_passes(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Concentration", category="Variable"),
            row("BERVO:0000001", "Soil carbon", attributes="BERVO:8000001"),
        ]))
        self.assertEqual(report.errors, [])

    def test_empty_relationship_cells_pass(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", attributes="", qualifiers=""),
        ]))
        self.assertEqual(report.errors, [])

    def test_na_placeholders_are_rejected_in_term_reference_columns(self):
        """Each value becomes an IRI, so NA would be emitted as a relative IRI (#44, #127)."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Concentration", category="Variable"),
            row("BERVO:0000001", "Soil carbon", attributes="NA",
                qualifiers="N/A", contexts="Concentration|NA"),
        ]))
        for column, token in (("attributes", "NA"), ("qualifiers", "N/A"), ("contexts", "NA")):
            self.assertTrue(
                any(f"{column} cannot be {token!r}" in e for e in report.errors), report.errors
            )
        self.assertEqual(len(report.errors), 3, report.errors)

    def test_na_placeholders_are_rejected_in_parent_and_xref_columns(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:0000001", "Soil carbon", category="NA", Parents="Variable|N/A",
                DbXrefs="none"),
        ]))
        for column, token in (("Category", "NA"), ("Parents", "N/A"), ("DbXrefs", "none")):
            self.assertTrue(
                any(f"{column} cannot be {token!r}" in e for e in report.errors), report.errors
            )
        self.assertEqual(len(report.errors), 3, report.errors)

    def test_placeholder_check_ignores_case(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", contexts="NONE", attributes="na"),
        ]))
        for column, token in (("contexts", "NONE"), ("attributes", "na")):
            self.assertTrue(
                any(f"{column} cannot be {token!r}" in e for e in report.errors), report.errors
            )
        self.assertFalse(any("not a term label" in w for w in report.warnings), report.warnings)

    def test_category_may_reference_a_label(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", category="Variable"),
        ]))
        self.assertEqual(report.errors, [])

    def test_unresolvable_category_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", category="Nonexistent grouping"),
        ]))
        self.assertTrue(any("neither a BERVO ID nor a term label" in e for e in report.errors), report.errors)

    def test_unresolvable_label_reference_is_a_warning(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", attributes="Nonexistent attribute"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("is not a term label" in w for w in report.warnings), report.warnings)

    def test_case_only_mismatch_suggests_the_canonical_label(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Boundary layer", category="Variable"),
            row("BERVO:0000001", "Soil carbon", contexts="Boundary Layer"),
        ]))
        self.assertTrue(
            any("did you mean 'Boundary layer'?" in w for w in report.warnings), report.warnings
        )

    def test_resolvable_label_reference_passes_silently(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Flux", category="Variable"),
            row("BERVO:0000001", "Soil carbon", attributes="Flux"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertFalse(any("is not a term label" in w for w in report.warnings), report.warnings)

    def test_has_units_holds_literals_not_references(self):
        """has_units is declared `A`, not `AI`; unit strings must not be resolved."""
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", has_units="g.h-1/{grid}|1"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertFalse(
            any("g.h-1/{grid}" in w for w in report.warnings),
            "unit literals must never be reported as unresolved term references",
        )

    def test_self_referential_relationship_warns(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Phosphorus", category="Variable", measurement_ofs="Phosphorus"),
            row("BERVO:8000002", "Flux", category="Variable", attributes="BERVO:8000002"),
            row("BERVO:0000001", "Soil phosphorus", measurement_ofs="Phosphorus", attributes="Flux"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertTrue(
            any("BERVO:8000001.measurement_ofs names the term itself" in w for w in report.warnings),
            report.warnings,
        )
        self.assertTrue(
            any("BERVO:8000002.attributes names the term itself" in w for w in report.warnings),
            report.warnings,
        )
        self.assertFalse(
            any("BERVO:0000001" in w and "names the term itself" in w for w in report.warnings),
            report.warnings,
        )

    def test_multiple_self_references_in_one_column_are_summarised(self):
        rows = [
            ROOT,
            row("BERVO:8000001", "Phosphorus", category="Variable", measurement_ofs="Phosphorus"),
            row("BERVO:8000002", "Nitrogen", category="Variable", measurement_ofs="Nitrogen"),
        ]
        summary = validator.validate(self.write(rows))
        self.assertEqual(len([w for w in summary.warnings if "measurement_ofs" in w]), 1, summary.warnings)
        self.assertTrue(any("2 row(s) name themselves in measurement_ofs" in w for w in summary.warnings))

        verbose = validator.validate(self.write(rows), verbose=True)
        self.assertEqual(len([w for w in verbose.warnings if "measurement_ofs names the term itself" in w]), 2)

    def test_orphan_class_warns_but_does_not_fail(self):
        report = validator.validate(self.write([ROOT, row("BERVO:8000001", "Loose concept", category="")]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("orphan class" in w for w in report.warnings), report.warnings)

    def test_root_is_not_reported_as_an_orphan(self):
        report = validator.validate(self.write([ROOT]))
        self.assertFalse(any("orphan class" in w for w in report.warnings), report.warnings)

    def test_concept_root_is_not_reported_as_an_orphan(self):
        """Concept heads the 8xxxxxx block beside Variable, so it has no parent either."""
        report = validator.validate(self.write([ROOT, row("BERVO:8000232", "Concept", category="")]))
        self.assertFalse(any("orphan class" in w for w in report.warnings), report.warnings)

    def test_obsolete_term_is_not_reported_as_an_orphan(self):
        """An obsoleted term leaves the hierarchy on purpose; it keeps its row and ID."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000002", "New concept", category="Variable"),
            row("BERVO:8000001", "obsolete Old concept", category="",
                obsolete="true", replaced_by="BERVO:8000002"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertFalse(any("orphan class" in w for w in report.warnings), report.warnings)

    def test_obsolete_label_without_flag_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:8000001", "obsolete Old concept", category=""),
        ]))
        self.assertTrue(any("obsolete is not 'true'" in e for e in report.errors), report.errors)

    def test_obsolete_flag_without_label_prefix_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:8000001", "Old concept", category="", obsolete="true"),
        ]))
        self.assertTrue(any("lacks the 'obsolete ' prefix" in e for e in report.errors), report.errors)

    def test_obsolete_term_with_a_parent_warns(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:8000001", "obsolete Old concept", obsolete="true"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("still has a Category" in w for w in report.warnings), report.warnings)

    def test_live_term_with_obsolete_parent_is_an_error(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "obsolete Old concept", category="", obsolete="true"),
            row("BERVO:8000002", "Child", category="obsolete Old concept"),
            row("BERVO:8000003", "Other child", category="Variable", **{"Parents": "BERVO:8000001"}),
        ]))
        self.assertEqual(len([e for e in report.errors if "as a parent" in e]), 2, report.errors)

    def test_live_term_referencing_obsolete_term_warns(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "obsolete Old concept", category="", obsolete="true"),
            row("BERVO:0000001", "Soil carbon", contexts="obsolete Old concept"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("references obsolete term" in w for w in report.warnings), report.warnings)

    def test_obsolete_term_as_restriction_filler_is_an_error(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "obsolete Chemical", category="", obsolete="true"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="obsolete Chemical"),
        ]))
        self.assertTrue(any("is an obsolete term" in e for e in report.errors), report.errors)

    def test_obsolete_term_keeping_relationships_warns(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "obsolete Old concept", category="", obsolete="true",
                contexts="Variable", replaced_by="BERVO:0000000"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("still carries relationships (contexts)" in w for w in report.warnings), report.warnings)

    def test_obsolete_term_keeping_restriction_filler_warns(self):
        """involves_chemicals emits a real axiom, so an obsolete row must shed it too."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000002", "Chemical", category="Variable"),
            row("BERVO:0000001", "obsolete Old var", category="", obsolete="true",
                involves_chemicals="Chemical"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertTrue(
            any("still carries relationships (involves_chemicals); leave involves_chemicals empty" in w
                for w in report.warnings),
            report.warnings,
        )

    def test_obsolete_relationship_warning_names_every_column(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000002", "Chemical", category="Variable"),
            row("BERVO:0000001", "obsolete Old var", category="", obsolete="true",
                contexts="Chemical", involves_chemicals="Chemical"),
        ]))
        self.assertEqual(report.errors, [])
        matching = [w for w in report.warnings if "still carries relationships" in w]
        self.assertEqual(len(matching), 1, report.warnings)
        self.assertIn("leave contexts, involves_chemicals empty", matching[0])

    def test_replaced_by_chain_into_obsolete_term_warns_distinctly(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "obsolete Older", category="", obsolete="true"),
            row("BERVO:8000002", "obsolete Old", category="", obsolete="true",
                replaced_by="BERVO:8000001"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertTrue(any("live successor" in w for w in report.warnings), report.warnings)

    def test_replaced_by_rejects_na(self):
        """No successor is an empty cell, not NA (#127)."""
        report = validator.validate(self.write([
            ROOT, row("BERVO:8000001", "obsolete Old concept", category="",
                      obsolete="true", replaced_by="NA"),
        ]))
        self.assertTrue(
            any("replaced_by cannot be 'NA'" in e for e in report.errors), report.errors
        )

    def test_replaced_by_must_name_an_existing_term(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:8000001", "obsolete Old concept", category="",
                      obsolete="true", replaced_by="BERVO:8999999"),
        ]))
        self.assertTrue(any("replaced_by references unknown term" in e for e in report.errors), report.errors)


class TestCrossReferences(ValidatorTestCase):
    """DbXrefs is `AI`, so a value ROBOT cannot expand becomes a broken IRI."""

    def test_non_curie_xref_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", DbXrefs="Class"),
        ]))
        self.assertTrue(
            any("is not a CURIE" in e for e in report.errors), report.errors
        )

    def test_resolvable_prefix_passes_silently(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", DbXrefs="CHEBI:17045"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertFalse(any("CHEBI" in w for w in report.warnings), report.warnings)

    def test_undeclared_prefix_warns_once_not_per_row(self):
        rows = [ROOT] + [
            row(f"BERVO:000000{i}", f"Term {i}", DbXrefs="NOTREAL:0000129")
            for i in range(1, 6)
        ]
        report = validator.validate(self.write(rows))
        hits = [w for w in report.warnings if "NOTREAL" in w]
        self.assertEqual(len(hits), 1, f"expected one grouped warning, got {hits}")
        self.assertIn("5 DbXrefs value(s)", hits[0])

    def test_multiple_undeclared_prefixes_each_get_one_warning(self):
        # Deliberately two prefixes that are neither OBO-registered nor declared
        # in bervo.Makefile -- a declared one would (correctly) not warn.
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:0000001", "A", DbXrefs="NOTREAL:0000129"),
            row("BERVO:0000002", "B", DbXrefs="ALSOFAKE:0000642"),
        ]))
        self.assertEqual(len([w for w in report.warnings if "NOTREAL" in w]), 1)
        self.assertEqual(len([w for w in report.warnings if "ALSOFAKE" in w]), 1)

    def test_prefix_declared_in_the_makefile_does_not_warn(self):
        """Regression: every prefix declared in bervo.Makefile must resolve.

        Covers MIXS, which once warned despite its declaration, and COMO (#129).
        """
        declared = sorted(validator.declared_prefixes() - {"BERVO", "oio"})
        if not declared:
            self.skipTest("no extra --add-prefix declarations to exercise")
        for prefix in declared:
            with self.subTest(prefix=prefix):
                report = validator.validate(self.write([
                    ROOT, row("BERVO:0000001", "A", DbXrefs=f"{prefix}:0000642"),
                ]))
                self.assertFalse(
                    any(prefix in w for w in report.warnings),
                    f"{prefix} is declared in bervo.Makefile but still warned",
                )

    def test_absolute_iri_xref_is_not_treated_as_a_curie(self):
        """An http(s) value is already resolved; 'http' is not a prefix."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:0000001", "Soil carbon",
                DbXrefs="http://purl.obolibrary.org/obo/CHEBI_17045"),
        ]))
        self.assertEqual(report.errors, [])
        self.assertFalse(any("http" in w for w in report.warnings), report.warnings)

    def test_split_xrefs_are_checked_individually(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", DbXrefs="CHEBI:17045|Class"),
        ]))
        self.assertEqual(len([e for e in report.errors if "is not a CURIE" in e]), 1)


class TestClassExpressionColumns(ValidatorTestCase):
    """`C <prop> some %` fillers must name a class, but are not parents."""

    def test_resolvable_filler_passes(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="Chemical"),
        ]))
        self.assertEqual(report.errors, [])

    def test_unresolvable_filler_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", involves_chemicals="Nonexistent"),
        ]))
        self.assertTrue(
            any("is not a class" in e for e in report.errors), report.errors
        )

    def test_filler_case_typo_gets_a_suggestion(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="chemical"),
        ]))
        self.assertTrue(any("did you mean 'Chemical'?" in e for e in report.errors), report.errors)

    def test_filler_does_not_count_as_a_parent(self):
        """A term with only a restriction filler is still an orphan."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:8000002", "Loose", category="", involves_chemicals="Chemical"),
        ]))
        self.assertTrue(any("orphan class" in w for w in report.warnings), report.warnings)


    def test_na_is_rejected_in_a_restriction_filler(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Soil carbon", involves_chemicals="NA"),
        ]))
        self.assertTrue(
            any("cannot be 'NA'" in e for e in report.errors), report.errors
        )

    def test_na_filler_on_obsolete_row_is_only_an_error(self):
        """A placeholder is not a relationship, as in the term-reference columns."""
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "obsolete Old var", category="", obsolete="true",
                      involves_chemicals="NA"),
        ]))
        self.assertTrue(any("cannot be 'NA'" in e for e in report.errors), report.errors)
        self.assertFalse(
            any("still carries relationships" in w for w in report.warnings), report.warnings
        )

    def test_split_fillers_are_checked_individually(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="Chemical|Nonexistent"),
        ]))
        self.assertEqual(len([e for e in report.errors if "is not a class" in e]), 1)

    def test_filler_without_subclasses_warns_once(self):
        """`some Chemical` with nothing under Chemical is inert (issue #56)."""
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="Chemical"),
            row("BERVO:0000002", "Soil nitrogen", involves_chemicals="Chemical"),
        ]))
        matching = [w for w in report.warnings if "has no subclasses" in w]
        self.assertEqual(len(matching), 1, report.warnings)
        self.assertIn("'Chemical'", matching[0])
        self.assertIn("2 row(s)", matching[0])

    def test_filler_with_a_subclass_is_not_inert(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:8000002", "Argon", category="Chemical"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="Chemical"),
        ]))
        self.assertFalse(any("has no subclasses" in w for w in report.warnings), report.warnings)

    def test_filler_given_as_id_sees_children_given_by_label(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:8000002", "Argon", category="BERVO:8000001"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="Chemical"),
            row("BERVO:0000002", "Soil nitrogen", involves_chemicals="BERVO:8000001"),
        ]))
        self.assertFalse(any("has no subclasses" in w for w in report.warnings), report.warnings)

    def test_obsolete_child_does_not_rescue_an_inert_filler(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Chemical", category="Variable"),
            row("BERVO:8000002", "obsolete Argon", category="Chemical", obsolete="true"),
            row("BERVO:0000001", "Soil carbon", involves_chemicals="Chemical"),
        ]))
        self.assertTrue(any("has no subclasses" in w for w in report.warnings), report.warnings)


class TestPrefixDeclarations(unittest.TestCase):
    """The resolvable-prefix set must track bervo.Makefile, not duplicate it."""

    def test_declared_prefixes_are_parsed_from_the_makefile(self):
        declared = validator.declared_prefixes()
        self.assertIn("BERVO", declared)
        self.assertIn("oio", declared)

    def test_makefile_prefixes_count_as_resolvable(self):
        """Doing what the warning says -- adding --add-prefix -- must silence it."""
        for prefix in validator.declared_prefixes():
            self.assertIn(prefix, validator.resolvable_prefixes())

    def test_every_makefile_prefix_used_in_the_template_resolves(self):
        report = validator.validate(REPO_ROOT / "src" / "ontology" / "bervo-src.csv")
        for warning in report.warnings:
            for prefix in validator.declared_prefixes():
                self.assertNotIn(
                    f"prefix {prefix!r}", warning,
                    f"{prefix} is declared in bervo.Makefile but still reported unresolvable",
                )

    def test_missing_makefile_degrades_gracefully(self):
        self.assertEqual(validator.declared_prefixes(Path("/nonexistent/bervo.Makefile")), set())


class TestFix(ValidatorTestCase):
    def test_fix_trims_trailing_empty_fields(self):
        path = self.write([ROOT, row("BERVO:0000001", "Soil carbon")])
        with path.open("a", encoding="utf-8", newline="") as handle:
            # One field wider than the header, the trailing one empty.
            handle.write("BERVO:0000002,Soil nitrogen,Variable" + "," * (len(HEADER) - 2) + "\r\n")

        self.assertTrue(any("fields but the header has" in e for e in validator.validate(path).errors))
        self.assertEqual(validator.fix(path), 1)
        self.assertEqual(validator.validate(path).errors, [])

    def test_fix_pads_short_rows(self):
        path = self.write([ROOT])
        with path.open("a", encoding="utf-8", newline="") as handle:
            handle.write("BERVO:0000002,Soil nitrogen,Variable\r\n")

        self.assertEqual(validator.fix(path), 1)
        rows = list(csv.reader(path.open(encoding="utf-8", newline="")))
        self.assertTrue(all(len(r) == len(HEADER) for r in rows))

    def test_fix_preserves_crlf_line_endings(self):
        path = self.write([ROOT], terminator="\r\n")
        with path.open("a", encoding="utf-8", newline="") as handle:
            handle.write("BERVO:0000002,Soil nitrogen,Variable\r\n")

        validator.fix(path)
        blob = path.read_bytes()
        self.assertNotIn(b"\n", blob.replace(b"\r\n", b""), "fix must not introduce bare LF into a CRLF file")

    def test_fix_preserves_lf_line_endings(self):
        path = self.write([ROOT], terminator="\n")
        with path.open("a", encoding="utf-8", newline="") as handle:
            handle.write("BERVO:0000002,Soil nitrogen,Variable\n")

        validator.fix(path)
        self.assertNotIn(b"\r", path.read_bytes(), "fix must not introduce CR into an LF file")

    def test_fix_leaves_non_empty_overflow_alone(self):
        path = self.write([ROOT])
        with path.open("a", encoding="utf-8", newline="") as handle:
            # One field wider than the header, and the overflow carries real data.
            handle.write("BERVO:0000002,Soil nitrogen,Variable" + "," * (len(HEADER) - 3) + ",oops\r\n")

        self.assertEqual(validator.fix(path), 0, "a row with real overflow data needs a human, not a trim")


class TestRealTemplate(unittest.TestCase):
    """The checked-in template must stay clean; this is what CI enforces."""

    def test_repository_template_has_no_errors(self):
        report = validator.validate(REPO_ROOT / "src" / "ontology" / "bervo-src.csv")
        self.assertEqual(report.errors, [], "src/ontology/bervo-src.csv has structural errors")

    def test_repository_restriction_fillers_are_not_inert(self):
        """Every `involves_chemicals` filler must keep its subclasses (issue #56)."""
        report = validator.validate(REPO_ROOT / "src" / "ontology" / "bervo-src.csv")
        self.assertEqual([w for w in report.warnings if "has no subclasses" in w], [])

    def test_repository_terms_are_not_both_kind_and_part_of_a_whole(self):
        """A warning fails nothing, so hold the checked-in template to it here (issue #201)."""
        report = validator.validate(REPO_ROOT / "src" / "ontology" / "bervo-src.csv")
        self.assertEqual([w for w in report.warnings if "a kind or a part" in w], [])

    def test_repository_measurement_ofs_do_not_name_themselves(self):
        """Cleared in issue #176; keep measurement_ofs free of self-references."""
        report = validator.validate(REPO_ROOT / "src" / "ontology" / "bervo-src.csv")
        self.assertEqual([w for w in report.warnings if "measurement_ofs" in w and "name" in w], [])

    def test_repository_self_reference_backlog_counts_are_pinned(self):
        """Pin pre-existing self-reference counts so new ones cannot hide in the summary."""
        from collections import Counter
        import re

        report = validator.validate(REPO_ROOT / "src" / "ontology" / "bervo-src.csv", verbose=True)
        counts = Counter()
        for warning in report.warnings:
            match = re.search(r"BERVO:\w+\.(\w+) names the term itself$", warning)
            if match:
                counts[match.group(1)] += 1
        expected = {"attributes": 36, "contexts": 19, "qualifiers": 15, "measured_ins": 2}
        self.assertEqual(
            dict(counts),
            expected,
            "Self-reference counts changed; clear any newly added self-reference or update "
            "this pin deliberately if you cleaned up part of the issue #176 backlog.",
        )

    def test_repository_near_duplicate_labels_are_pinned(self):
        """Pin pre-existing near-duplicate warnings so new typos fail CI (issue #52)."""
        report = validator.validate(REPO_ROOT / "src" / "ontology" / "bervo-src.csv")
        pattern = re.compile(
            r"near-duplicate label: (.+) \(row \d+\) and (.+) \(row \d+\) differ by one edit$"
        )
        found = set()
        for warning in report.warnings:
            if "near-duplicate label:" not in warning:
                continue
            match = pattern.search(warning)
            self.assertIsNotNone(match, f"Unexpected near-duplicate warning format: {warning}")
            found.add(frozenset((ast.literal_eval(match.group(1)), ast.literal_eval(match.group(2)))))

        expected = {
            frozenset((
                "Total root internal oxygen flux taken away from root oxygen gas",
                "Total root internal oxygen flux take away from root oxygen gas",
            )),
            frozenset(("Methylnaphthalene", "Ethylnaphthalene")),
            frozenset(("Chloromethane", "Chloroethane")),
            frozenset(("Dichloromethane", "Dichloroethane")),
            frozenset(("Methane delta carbon-13", "Ethane delta carbon-13")),
            frozenset(("Atmosphere methane mass content", "Atmosphere ethane mass content")),
            frozenset(("Atmosphere methanol mass content", "Atmosphere ethanol mass content")),
            frozenset(("Atmosphere CFC-113 mass content", "Atmosphere CFC-113a mass content")),
            frozenset(("Atmosphere methane molar amount", "Atmosphere ethane molar amount")),
            frozenset(("Atmosphere methanol molar amount", "Atmosphere ethanol molar amount")),
            frozenset(("Atmosphere CFC-113 molar amount", "Atmosphere CFC-113a molar amount")),
        }
        self.assertEqual(
            found,
            expected,
            "Near-duplicate label warnings changed; fix any newly introduced typo or update "
            "this pin deliberately if you resolved an existing pair (e.g. BERVO:0000404/0000407) "
            "or added an intentional near-duplicate such as a meth-/eth- pair.",
        )


class TestPartOf(ValidatorTestCase):
    """``part_ofs`` is a `some` restriction on the part's row (issue #201)."""

    WHOLE = row("BERVO:0000002", "Total water potential")

    def test_label_and_id_fillers_pass(self):
        report = validator.validate(self.write([
            ROOT, self.WHOLE,
            row("BERVO:0000001", "Osmotic potential", part_ofs="Total water potential"),
            row("BERVO:0000003", "Turgor potential", part_ofs="BERVO:0000002"),
        ]))
        self.assertEqual(report.errors, [])

    def test_a_whole_with_no_subclasses_is_not_inert(self):
        report = validator.validate(self.write([
            ROOT, self.WHOLE,
            row("BERVO:0000001", "Osmotic potential", part_ofs="Total water potential"),
        ]))
        self.assertEqual([w for w in report.warnings if "has no subclasses" in w], [])

    def test_unknown_filler_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Osmotic potential", part_ofs="Nonexistent"),
        ]))
        self.assertTrue(any("part_ofs restriction filler 'Nonexistent'" in e for e in report.errors))

    def test_na_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:0000001", "Osmotic potential", part_ofs="NA"),
        ]))
        self.assertTrue(any("part_ofs is a restriction filler" in e for e in report.errors))

    def test_obsolete_filler_is_an_error(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:0000002", "obsolete Total water potential", category="", obsolete="true"),
            row("BERVO:0000001", "Osmotic potential", part_ofs="obsolete Total water potential"),
        ]))
        self.assertTrue(any("is an obsolete term" in e for e in report.errors))

    def test_term_cannot_be_part_of_itself(self):
        for filler in ("Osmotic potential", "BERVO:0000001"):
            with self.subTest(filler=filler):
                report = validator.validate(self.write([
                    ROOT, row("BERVO:0000001", "Osmotic potential", part_ofs=filler),
                ]))
                self.assertTrue(any("names the term itself" in e for e in report.errors))

    def test_cycle_is_an_error(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:0000001", "Osmotic potential", part_ofs="Total water potential"),
            row("BERVO:0000002", "Total water potential", part_ofs="BERVO:0000003"),
            row("BERVO:0000003", "Turgor potential", part_ofs="Osmotic potential"),
        ]))
        cycles = [e for e in report.errors if "forms a cycle" in e]
        self.assertEqual(len(cycles), 1, report.errors)
        self.assertIn("BERVO:0000001 -> BERVO:0000002 -> BERVO:0000003 -> BERVO:0000001", cycles[0])

    def test_shared_whole_is_not_a_cycle(self):
        report = validator.validate(self.write([
            ROOT, self.WHOLE,
            row("BERVO:0000003", "Soil potential", part_ofs="Total water potential"),
            row("BERVO:0000001", "Osmotic potential", part_ofs="Total water potential|Soil potential"),
        ]))
        self.assertEqual(report.errors, [])

    def test_whole_that_is_also_an_ancestor_warns(self):
        report = validator.validate(self.write([
            ROOT, self.WHOLE,
            row("BERVO:0000003", "Soil potential", category="Total water potential"),
            row("BERVO:0000001", "Osmotic potential", category="BERVO:0000003",
                part_ofs="Total water potential"),
        ]))
        self.assertEqual(report.errors, [])
        warnings = [w for w in report.warnings if "a kind or a part" in w]
        self.assertEqual(len(warnings), 1, report.warnings)
        self.assertIn("names BERVO:0000002, which is also an ancestor", warnings[0])

    def test_whole_that_is_also_a_descendant_warns(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:0000001", "Osmotic potential", part_ofs="BERVO:0000002"),
            row("BERVO:0000002", "Total water potential", category="Osmotic potential"),
        ]))
        warnings = [w for w in report.warnings if "a kind or a part" in w]
        self.assertEqual(len(warnings), 1, report.warnings)
        self.assertIn("names BERVO:0000002, which is also a descendant", warnings[0])

    def test_sibling_whole_does_not_warn(self):
        report = validator.validate(self.write([
            ROOT, self.WHOLE,
            row("BERVO:0000001", "Osmotic potential", part_ofs="Total water potential"),
        ]))
        self.assertEqual([w for w in report.warnings if "a kind or a part" in w], [])

    def test_only_the_declared_external_properties_are_accepted(self):
        property_row = dict(category="", type_="owl:ObjectProperty")
        for pid, label in (("BFO:0000050", "part of"), ("BFO:0000051", "has part")):
            with self.subTest(pid=pid):
                report = validator.validate(self.write([ROOT, row(pid, label, **property_row)]))
                self.assertEqual(report.errors, [])
                self.assertEqual([w for w in report.warnings if "no Category" in w], [])
        report = validator.validate(self.write([ROOT, row("BFO:0000052", "undeclared", **property_row)]))
        self.assertTrue(any("known property ID" in e for e in report.errors))


class TestHasPart(ValidatorTestCase):
    """``has_parts`` is a `some` restriction on the whole's row (issue #60)."""

    PART = row("BERVO:8000167", "Nitrogen")

    def test_label_and_id_fillers_pass(self):
        report = validator.validate(self.write([
            ROOT, self.PART,
            row("BERVO:8000165", "Urea", has_parts="Nitrogen"),
            row("BERVO:8000015", "Ammonia", has_parts="BERVO:8000167"),
        ]))
        self.assertEqual(report.errors, [])

    def test_a_part_with_no_subclasses_is_not_inert(self):
        report = validator.validate(self.write([
            ROOT, self.PART,
            row("BERVO:8000165", "Urea", has_parts="Nitrogen"),
        ]))
        self.assertEqual([w for w in report.warnings if "has no subclasses" in w], [])

    def test_unknown_filler_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:8000165", "Urea", has_parts="Nonexistent"),
        ]))
        self.assertTrue(any("has_parts restriction filler 'Nonexistent'" in e for e in report.errors))

    def test_na_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, row("BERVO:8000165", "Urea", has_parts="NA"),
        ]))
        self.assertTrue(any("has_parts is a restriction filler" in e for e in report.errors))

    def test_obsolete_filler_is_an_error(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000167", "obsolete Nitrogen", category="", obsolete="true"),
            row("BERVO:8000165", "Urea", has_parts="obsolete Nitrogen"),
        ]))
        self.assertTrue(any("is an obsolete term" in e for e in report.errors))

    def test_term_cannot_have_itself_as_part(self):
        for filler in ("Urea", "BERVO:8000165"):
            with self.subTest(filler=filler):
                report = validator.validate(self.write([
                    ROOT, row("BERVO:8000165", "Urea", has_parts=filler),
                ]))
                self.assertTrue(any("names the term itself" in e for e in report.errors))

    def test_cycle_is_an_error(self):
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Compound A", has_parts="Compound B"),
            row("BERVO:8000002", "Compound B", has_parts="BERVO:8000003"),
            row("BERVO:8000003", "Compound C", has_parts="Compound A"),
        ]))
        cycles = [e for e in report.errors if "forms a cycle" in e]
        self.assertEqual(len(cycles), 1, report.errors)
        self.assertIn("BERVO:8000001 -> BERVO:8000002 -> BERVO:8000003 -> BERVO:8000001", cycles[0])

    def test_part_that_is_also_an_ancestor_warns(self):
        report = validator.validate(self.write([
            ROOT, self.PART,
            row("BERVO:8000165", "Urea", category="Nitrogen", has_parts="Nitrogen"),
        ]))
        self.assertEqual(report.errors, [])
        warnings = [w for w in report.warnings if "a kind or a part" in w]
        self.assertEqual(len(warnings), 1, report.warnings)
        self.assertIn("names BERVO:8000167, which is also an ancestor", warnings[0])

    def test_same_filler_in_part_ofs_and_has_parts_is_an_error(self):
        report = validator.validate(self.write([
            ROOT, self.PART,
            row("BERVO:8000165", "Urea", part_ofs="Nitrogen", has_parts="Nitrogen"),
        ]))
        self.assertTrue(
            any("names BERVO:8000167 in both part_ofs and has_parts" in e for e in report.errors),
            report.errors,
        )

    def test_mixed_part_ofs_and_has_parts_cycle_is_an_error(self):
        # Whole->part edges: A->B, B->C (has_parts) and A->C (C part_of A) form a DAG, not a cycle.
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Compound A", has_parts="Compound B"),
            row("BERVO:8000002", "Compound B", has_parts="Compound C"),
            row("BERVO:8000003", "Compound C", part_ofs="Compound A"),
        ]))
        self.assertEqual(report.errors, [])
        # Whole->part edges: A->B, B->C (has_parts) and C->A (A part_of C) form C->A->B->C.
        report = validator.validate(self.write([
            ROOT,
            row("BERVO:8000001", "Compound A", has_parts="Compound B", part_ofs="Compound C"),
            row("BERVO:8000002", "Compound B", has_parts="Compound C"),
            row("BERVO:8000003", "Compound C"),
        ]))
        cycles = [e for e in report.errors if "mixed mereology cycle" in e]
        self.assertEqual(len(cycles), 1, report.errors)


class TestUnits(ValidatorTestCase):
    """``has_units`` holds UCUM (issues #14, #88)."""

    def unit_errors(self, units):
        report = validator.validate(self.write([ROOT, row("BERVO:0000001", "Soil carbon", has_units=units)]))
        return [e for e in report.errors if "has_units" in e]

    def test_valid_units_pass(self):
        for units in ("NA", "1", "g.h-1/{grid}", "g{C}.m-3", "MJ/{grid}/{step}", "Cel|K", "s.d-1"):
            with self.subTest(units=units):
                self.assertEqual(self.unit_errors(units), [])

    def test_none_is_retired(self):
        errors = self.unit_errors("NONE")
        self.assertTrue(any("retired" in e and "'1'" in e for e in errors), errors)

    def test_space_is_rejected(self):
        self.assertTrue(any("whitespace" in e for e in self.unit_errors("g d-2 h-1")))
        self.assertTrue(any("whitespace" in e for e in self.unit_errors("g\th-1")))

    def test_day_with_an_exponent_other_than_one_is_rejected(self):
        # Valid UCUM (grams per day squared), but never what an EcoSIM d-2 means.
        errors = self.unit_errors("g.d-2")
        self.assertTrue(any("'d' is the day" in e for e in errors), errors)

    def test_multiplying_after_a_division_is_rejected(self):
        errors = self.unit_errors("g/{grid}.h")
        self.assertTrue(any("left to right" in e for e in errors), errors)

    def test_each_value_of_a_multi_valued_cell_is_checked(self):
        self.assertTrue(self.unit_errors("m.s-1|NONE"))

    @unittest.skipIf(validator.ucum_parser() is None, "ucumvert is not installed")
    def test_invalid_ucum_is_rejected(self):
        errors = self.unit_errors("Mpa")
        self.assertTrue(any("not valid UCUM" in e for e in errors), errors)


class TestIdRanges(ValidatorTestCase):
    """``bervo-idranges.owl`` declares the active prefix and numeric blocks (issue #40)."""

    def test_checked_in_idranges_matches_bervo_scheme(self):
        idranges = REPO_ROOT / "src" / "ontology" / "bervo-idranges.owl"
        id_prefix, ranges, unparsed = validator.load_id_ranges(idranges)
        self.assertEqual(id_prefix, validator.EXPECTED_ID_PREFIX)
        self.assertEqual(unparsed, [])
        self.assertEqual(
            ranges,
            [
                (0, 999999, "variables"),
                (8000000, 8999999, "concepts"),
                (9000000, 9999999, "grouping classes"),
            ],
        )

    def test_out_of_range_id_warns_against_idranges_file(self):
        csv_path = self.write([ROOT, row("BERVO:1000001", "Unallocated range term")])
        idranges = REPO_ROOT / "src" / "ontology" / "bervo-idranges.owl"
        (csv_path.parent / "bervo-idranges.owl").write_text(idranges.read_text(encoding="utf-8"), encoding="utf-8")
        report = validator.validate(csv_path)
        self.assertEqual(report.errors, [])
        self.assertTrue(any("outside the allocated blocks" in w for w in report.warnings), report.warnings)

    def test_stale_idprefix_in_idranges_is_an_error(self):
        csv_path = self.write([ROOT, row("BERVO:0000001", "Valid term")])
        stale = (REPO_ROOT / "src" / "ontology" / "bervo-idranges.owl").read_text(encoding="utf-8").replace(
            "https://w3id.org/bervo/BERVO_",
            "http://purl.obolibrary.org/obo/BERVO_",
        )
        (csv_path.parent / "bervo-idranges.owl").write_text(stale, encoding="utf-8")
        report = validator.validate(csv_path)
        self.assertTrue(any("idprefix" in e for e in report.errors), report.errors)
        self.assertFalse(any(e.startswith("row 1:") for e in report.errors), report.errors)

    def test_missing_idprefix_reports_clear_error(self):
        csv_path = self.write([ROOT, row("BERVO:0000001", "Valid term")])
        text = (REPO_ROOT / "src" / "ontology" / "bervo-idranges.owl").read_text(encoding="utf-8")
        stripped = validator.re.sub(r'\s*idprefix:\s*"[^"]+",?\n', "\n", text)
        self.assertNotEqual(stripped, text)
        (csv_path.parent / "bervo-idranges.owl").write_text(stripped, encoding="utf-8")
        report = validator.validate(csv_path)
        self.assertTrue(any("declares no idprefix" in e for e in report.errors), report.errors)

    def test_idranges_block_without_allocatedto_still_parses(self):
        text = (REPO_ROOT / "src" / "ontology" / "bervo-idranges.owl").read_text(encoding="utf-8")
        stripped = validator.re.sub(
            r'^\s*Annotations:\s*\n\s*allocatedto:\s*"variables"\s*\n',
            "",
            text,
            flags=validator.re.MULTILINE,
        )
        self.assertNotEqual(stripped, text)
        tmp = Path(self.tmp.name) / "no-alloc-idranges.owl"
        tmp.write_text(stripped, encoding="utf-8")
        _, ranges, unparsed = validator.load_id_ranges(tmp)
        self.assertEqual(unparsed, [])
        self.assertEqual(
            ranges,
            [
                (0, 999999, "idrange:1"),
                (8000000, 8999999, "concepts"),
                (9000000, 9999999, "grouping classes"),
            ],
        )

    def test_reversed_bound_order_parses_cleanly(self):
        text = (REPO_ROOT / "src" / "ontology" / "bervo-idranges.owl").read_text(encoding="utf-8")
        flipped = text.replace(">= 8000000 , <= 8999999", "<= 8999999 , >= 8000000")
        self.assertNotEqual(flipped, text)
        tmp = Path(self.tmp.name) / "flipped-idranges.owl"
        tmp.write_text(flipped, encoding="utf-8")
        _, ranges, unparsed = validator.load_id_ranges(tmp)
        self.assertEqual(unparsed, [])
        self.assertIn((8000000, 8999999, "concepts"), ranges)

    def test_unparseable_idrange_block_is_an_error(self):
        csv_path = self.write([ROOT, row("BERVO:0000001", "Valid term")])
        text = (REPO_ROOT / "src" / "ontology" / "bervo-idranges.owl").read_text(encoding="utf-8")
        broken = text.replace("xsd:integer[>= 8000000 , <= 8999999]", "xsd:integer[> 8000000]")
        self.assertNotEqual(broken, text)
        (csv_path.parent / "bervo-idranges.owl").write_text(broken, encoding="utf-8")
        report = validator.validate(csv_path)
        self.assertTrue(any("unparseable xsd:integer facet in idrange:2" in e for e in report.errors), report.errors)
        self.assertFalse(any(e.startswith("row 1:") for e in report.errors), report.errors)


class TestNearDuplicateLabels(ValidatorTestCase):
    """Edit-distance near-duplicate label warnings (issue #52)."""

    def near_dup_warnings(self, rows):
        report = validator.validate(self.write([ROOT, *rows]))
        self.assertEqual(report.errors, [])
        return [w for w in report.warnings if "near-duplicate label" in w]

    def test_missing_letter_typo_warns(self):
        # Exact regression from issue #52: 'Suburface irrigation' vs 'Subsurface irrigation'.
        warnings = self.near_dup_warnings([
            row("BERVO:8000258", "Suburface irrigation"),
            row("BERVO:8000557", "Subsurface irrigation"),
        ])
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn("Subsurface irrigation", warnings[0])
        self.assertIn("Suburface irrigation", warnings[0])

    def test_extra_letter_typo_warns(self):
        warnings = self.near_dup_warnings([
            row("BERVO:0000001", "Soil moisture"),
            row("BERVO:0000002", "Soil moisturee"),
        ])
        self.assertEqual(len(warnings), 1, warnings)

    def test_adjacent_transposition_typo_warns(self):
        warnings = self.near_dup_warnings([
            row("BERVO:0000001", "Soil temperature"),
            row("BERVO:0000002", "Soil tempreature"),
        ])
        self.assertEqual(len(warnings), 1, warnings)

    def test_digit_transposition_warns(self):
        warnings = self.near_dup_warnings([
            row("BERVO:0000001", "Carbon-13 soil content"),
            row("BERVO:0000002", "Carbon-31 soil content"),
        ])
        self.assertEqual(len(warnings), 1, warnings)

    def test_single_char_domain_substitutions_do_not_warn(self):
        warnings = self.near_dup_warnings([
            row("BERVO:0000001", "Soil nitrate content"),
            row("BERVO:0000002", "Soil nitrite content"),
            row("BERVO:0000003", "Micropore fraction"),
            row("BERVO:0000004", "Macropore fraction"),
            row("BERVO:0000005", "Sea ice x velocity"),
            row("BERVO:0000006", "Sea ice y velocity"),
        ])
        self.assertEqual(warnings, [])

    def test_short_transposition_altitude_latitude_does_not_warn(self):
        warnings = self.near_dup_warnings([
            row("BERVO:8000099", "Altitude"),
            row("BERVO:8000395", "Latitude"),
        ])
        self.assertEqual(warnings, [])

    def test_obsolete_typo_row_does_not_warn(self):
        warnings = self.near_dup_warnings([
            row("BERVO:8000258", "obsolete Suburface irrigation", category="", obsolete="true",
                replaced_by="BERVO:8000557"),
            row("BERVO:8000557", "Subsurface irrigation"),
        ])
        self.assertEqual(warnings, [])

    def test_digit_edits_extra_tokens_and_equations_do_not_warn(self):
        warnings = self.near_dup_warnings([
            row("BERVO:0000001", "PM1 ambient aerosol optical thickness"),
            row("BERVO:0000002", "PM10 ambient aerosol optical thickness"),
            row("BERVO:0000003", "Ultraviolet radiation"),
            row("BERVO:0000004", "Ultraviolet A radiation"),
            row("BERVO:0000005", "Plant tissue alkyl content"),
            row("BERVO:0000006", "Plant tissue N-alkyl content"),
            row("BERVO:0000007", "Equilibrium constant for CaSO4(s)=Ca(2+)+SO4(2-)"),
            row("BERVO:0000008", "Equilibrium constant for CaSO4=Ca(2+)+SO4(2-)"),
        ])
        self.assertEqual(warnings, [])


if __name__ == "__main__":
    unittest.main()
