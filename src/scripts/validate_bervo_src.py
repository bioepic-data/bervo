#!/usr/bin/env python3
"""Structural validator for the BERVO ROBOT template (``src/ontology/bervo-src.csv``).

``bervo-src.csv`` is the source of truth for BERVO. Everything else -- the OWL
component, the release artefacts, the browser JSON -- is generated from it. ROBOT
happily builds a broken ontology from a subtly broken template, so this script
checks the invariants ROBOT does not, before a build is ever attempted.

Run it directly, via ``just validate``, or as a Claude Code hook after any edit
to the template.

Exit status is 0 when there are no errors (warnings alone do not fail), 1 when
at least one error was found, and 2 when the template could not be read at all.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from next_id import DEFAULT_RETIRED, load_retired_ids  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_TEMPLATE = REPO_ROOT / "src" / "ontology" / "bervo-src.csv"


# Minimum normalised length for edit-distance near-duplicate label warnings (#52).
# At >= 9, single-character insertions/deletions and adjacent transpositions catch
# typos like 'Suburface irrigation' <-> 'Subsurface irrigation' while skipping short
# unrelated transpositions such as 'Altitude' <-> 'Latitude' (length 8).
# Single-character substitutions, digit insertions/deletions (PM1 vs PM10,
# 2-day vs 20-day), chemical equations containing '=', and pairs with different
# token counts (Ultraviolet radiation vs Ultraviolet A radiation, alkyl vs
# N-alkyl) are excluded to keep the false-positive rate low on scientific
# terminology. Adjacent digit transpositions (e.g. Carbon-13 vs Carbon-31) remain
# flagged as plausible typos.
NEAR_DUP_MIN_LEN = 9


def _label_token_count(label: str) -> int:
    text = unicodedata.normalize("NFKD", label)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return len(re.findall(r"[a-z0-9]+", text.casefold()))


def _check_near_duplicate_labels(
    live_norm_labels: dict[str, tuple[int, str]],
    report: "Report",
) -> None:
    """Warn on live label pairs differing by one non-digit indel or adjacent transposition."""
    token_counts = {k: _label_token_count(lbl) for k, (_, lbl) in live_norm_labels.items()}
    reported: set[tuple[int, int]] = set()

    def _record(line_a: int, label_a: str, line_b: int, label_b: str) -> None:
        if "=" in label_a or "=" in label_b:
            return
        pair = (min(line_a, line_b), max(line_a, line_b))
        if pair in reported:
            return
        reported.add(pair)
        first_line, first_label = (line_a, label_a) if line_a < line_b else (line_b, label_b)
        later_line, later_label = (line_b, label_b) if line_a < line_b else (line_a, label_a)
        report.warn(
            later_line,
            f"near-duplicate label: {first_label!r} (row {first_line}) and "
            f"{later_label!r} (row {later_line}) differ by one edit",
        )

    for norm_key, (line, label) in live_norm_labels.items():
        if len(norm_key) < NEAR_DUP_MIN_LEN:
            continue
        tok_count = token_counts[norm_key]
        # 1. Single non-digit deletion (catches every 1-edit insertion/deletion pair).
        for i, ch in enumerate(norm_key):
            if ch.isdigit():
                continue
            deleted = norm_key[:i] + norm_key[i + 1 :]
            if (
                len(deleted) >= NEAR_DUP_MIN_LEN
                and deleted in live_norm_labels
                and token_counts[deleted] == tok_count
            ):
                other_line, other_label = live_norm_labels[deleted]
                _record(line, label, other_line, other_label)
        # 2. Adjacent-character transposition.
        for i in range(len(norm_key) - 1):
            if norm_key[i] == norm_key[i + 1]:
                continue
            swapped = norm_key[:i] + norm_key[i + 1] + norm_key[i] + norm_key[i + 2 :]
            if swapped in live_norm_labels and token_counts[swapped] == tok_count:
                other_line, other_label = live_norm_labels[swapped]
                _record(line, label, other_line, other_label)


def _normalise_label(label: str) -> str:
    """Collapse case, whitespace, punctuation, and diacritics for near-duplicate detection.

    Note: stripping punctuation means reaction labels differing only in ``+``/``-``
    would collide (a known trade-off; zero such pairs exist in the template today).
    """
    decomposed = unicodedata.normalize("NFKD", label.casefold())
    stripped = "".join(c for c in decomposed if not unicodedata.combining(c))
    return re.sub(r"[\W_]+", "", stripped)

# The template's first row is human-readable headers and its second row is the
# ROBOT template string for each column. Data starts on the third row, which is
# spreadsheet row 3.
FIRST_DATA_ROW = 3

NUMERIC_ID = re.compile(r"^BERVO:\d{7}$")

# Properties predate the numeric ID scheme and keep mnemonic local names.
# New properties are rare; add them here deliberately rather than loosening the
# ID pattern.
MNEMONIC_IDS = {
    "BERVO:has_unit",
    "BERVO:Qualifier",
    "BERVO:Attribute",
    "BERVO:measured_in",
    "BERVO:measurement_of",
    "BERVO:Context",
    "BERVO:has_value_type",
    "BERVO:involves_taxa",
    "BERVO:involves_chemicals",
}

# Published relations reused under their own IDs rather than minted as BERVO terms.
# ``part of`` and ``has part`` need template rows because ROBOT can parse
# ``C BFO:0000050 some %`` and ``C BFO:0000051 some %`` only when the properties
# are declared in the template (issues #201, #60).
EXTERNAL_PROPERTY_IDS = {"BFO:0000050", "BFO:0000051"}

# Numeric IDs are allocated in blocks by term kind. See AGENTS.md and
# src/ontology/bervo-idranges.owl (which the validator reads when present,
# falling back to ID_BLOCKS for standalone synthetic templates).
EXPECTED_ID_PREFIX = "https://w3id.org/bervo/BERVO_"
DEFAULT_IDRANGES_NAME = "bervo-idranges.owl"
ID_BLOCKS = {
    0: "variable",
    8: "concept",
    9: "grouping class",
}

IDRANGES_PREFIX_RE = re.compile(r'idprefix:\s*"([^"]+)"')
IDRANGES_HEADER_RE = re.compile(r"^\s*(idrange:\d+)\b")
IDRANGES_ALLOC_RE = re.compile(r'allocatedto:\s*"([^"]+)"')
IDRANGES_FACET_RE = re.compile(
    r"xsd:integer\[\s*(?:"
    r">=\s*(?P<lo1>\d+)\s*,\s*<=\s*(?P<hi1>\d+)"
    r"|<=\s*(?P<hi2>\d+)\s*,\s*>=\s*(?P<lo2>\d+)"
    r")\s*\]"
)


def load_id_ranges(
    path: Path,
) -> tuple[str | None, list[tuple[int, int, str]], list[str]]:
    """Parse ``idprefix``, declared ``(lo, hi, label)`` ranges, and unparsed ``idrange:N`` names."""
    text = path.read_text(encoding="utf-8")
    prefix_match = IDRANGES_PREFIX_RE.search(text)
    id_prefix = prefix_match.group(1) if prefix_match else None
    ranges: list[tuple[int, int, str]] = []
    unparsed: list[str] = []
    for chunk in re.split(r"(?m)^\s*Datatype:", text)[1:]:
        header_match = IDRANGES_HEADER_RE.match(chunk)
        if not header_match:
            continue
        block_name = header_match.group(1)
        facet_match = IDRANGES_FACET_RE.search(chunk)
        if not facet_match:
            unparsed.append(block_name)
            continue
        lo = int(facet_match.group("lo1") or facet_match.group("lo2"))
        hi = int(facet_match.group("hi1") or facet_match.group("hi2"))
        alloc_match = IDRANGES_ALLOC_RE.search(chunk)
        label = alloc_match.group(1) if alloc_match else block_name
        ranges.append((lo, hi, label))
    return id_prefix, ranges, unparsed


VALID_TYPES = {"Class", "owl:Class", "owl:AnnotationProperty", "owl:ObjectProperty"}

# Placeholder spellings of an empty cell. Rejected in the term-reference and
# restriction columns, where each value becomes an IRI; skipped elsewhere.
# Compared casefolded, so "NONE" and "na" are caught too.
NULL_TOKENS = {"", "na", "n/a", "none"}

# Columns declared ``AI`` in the ROBOT type row: each value is resolved to an
# IRI, so it must name an existing term -- either as a CURIE or as a label.
TERM_REF_COLUMNS = (
    "qualifiers",
    "attributes",
    "measured_ins",
    "measurement_ofs",
    "contexts",
    "value_types",
    "replaced_by",
)

# ``AT owl:deprecated^^xsd:boolean``: the deprecation flag. It must agree with the
# ``obsolete `` label prefix, or ROBOT report calls the label misused.
OBSOLETE_COLUMN = "obsolete"
# ``AI IAO:0100001``: the successor of an obsoleted term. Checked as a term
# reference like the rest of TERM_REF_COLUMNS, but it is not a relationship an
# obsolete row should have shed.
REPLACED_BY_COLUMN = "replaced_by"

# Declared ``A`` rather than ``AI``: the value is a literal (a unit string such
# as "g.h-1/{grid}"), not a reference. Never resolve these against the term list.
LITERAL_COLUMNS = ("has_units",)

# ``has_units`` holds UCUM (https://ucum.org/ucum), case-sensitive, with
# exponents joined by "." and a grid-cell total marked by a trailing "/{grid}".
# "NA" means no unit applies; a dimensionless number is UCUM's "1".
UNITS_COLUMN = "has_units"
UNITS_NO_UNIT = "NA"
# Retired sentinel (issues #14, #88): a dimensionless number is now "1".
UNITS_RETIRED = {"NONE": "1"}
# A UCUM atom with an exponent, after annotations are removed: "d-2", "m3".
UCUM_EXPONENT_ATOM = re.compile(r"^([A-Za-z]+)([+-]?\d+)$")

try:  # Optional: a full UCUM grammar. Without it only the local rules run.
    from ucumvert import get_ucum_parser as _get_ucum_parser
except ImportError:  # pragma: no cover - exercised only where it is missing
    _get_ucum_parser = None
_UCUM_PARSER = None


def ucum_parser():
    """The ucumvert parser, built once, or None when ucumvert is not installed."""
    global _UCUM_PARSER
    if _UCUM_PARSER is None and _get_ucum_parser is not None:
        _UCUM_PARSER = _get_ucum_parser()
    return _UCUM_PARSER


def unit_problems(token: str) -> list[str]:
    """Why one ``has_units`` value is not an acceptable UCUM string, if it is not.

    Checks BERVO's own rules first, since they catch strings the grammar accepts
    but that mean something else, then the UCUM grammar when ucumvert is present.
    """
    if token in UNITS_RETIRED:
        return [f"{token!r} is retired; write {UNITS_RETIRED[token]!r}"]
    if any(ch.isspace() for ch in token):
        return [f"{token!r} contains whitespace; UCUM has none, and joins units with '.'"]
    problems = []
    bare = re.sub(r"\{[^{}]*\}", "", token)
    # UCUM reads "/" and "." left to right, so "g/{grid}.h" is g.h per grid.
    # Keep every division at the end: once a "/" appears, only "/" may follow.
    depth, seen_slash = 0, False
    for ch in bare:
        depth += ch == "("
        depth -= ch == ")"
        if depth == 0 and ch == "/":
            seen_slash = True
        elif depth == 0 and ch == "." and seen_slash:
            problems.append(
                f"{token!r} multiplies after a '/'; UCUM reads left to right, so put "
                f"exponents first and every '/' at the end"
            )
            break
    for part in re.split(r"[./()]", bare):
        match = UCUM_EXPONENT_ATOM.match(part)
        if match and match.group(1) == "d" and abs(int(match.group(2))) != 1:
            problems.append(
                f"{token!r} has {part!r}; 'd' is the day in UCUM, and an EcoSIM grid-cell "
                f"total is written with a trailing '/{{grid}}'"
            )
    parser = ucum_parser()
    if parser is not None:
        try:
            parser.parse(token)
        except Exception:  # lark raises several exception types for bad input
            problems.append(f"{token!r} is not valid UCUM")
    return problems

# ``DbXrefs`` is declared ``AI oio:hasDbXref``, so every value is emitted as an
# IRI. A value that is not a CURIE becomes a *relative* IRI, and a CURIE ROBOT
# cannot expand stays an unexpanded CURIE. Both are silently meaningless -- so the
# shape of these values matters.
XREF_COLUMN = "DbXrefs"
CURIE = re.compile(r"^([A-Za-z][A-Za-z0-9_.]*):(\S+)$")

# Prefixes ROBOT expands to an absolute IRI without extra configuration (the OBO
# prefix map). A CURIE using anything else needs an explicit --add-prefix in
# src/ontology/bervo.Makefile, or it is emitted as an unexpanded CURIE.
OBO_XREF_PREFIXES = {
    "AGRO", "BFO", "CHEBI", "CHMO", "CL", "COB", "ENVO", "GO", "IAO", "NCBITaxon", "NCIT",
    "OBI", "OM", "PATO", "PO", "RO", "UBERON", "UO",
}

# Prefixes declared explicitly for the component build. Parsed from the Makefile
# rather than duplicated here, so that adding a --add-prefix there is enough to
# satisfy this check -- which is exactly what the warning tells you to do.
MAKEFILE = REPO_ROOT / "src" / "ontology" / "bervo.Makefile"
ADD_PREFIX = re.compile(r"--add-prefix\s+['\"]\s*([A-Za-z][A-Za-z0-9_.]*)\s*:")


def declared_prefixes(makefile: Path = MAKEFILE) -> set[str]:
    """Prefixes passed to `robot template` via --add-prefix."""
    try:
        return set(ADD_PREFIX.findall(makefile.read_text(encoding="utf-8")))
    except OSError:
        return set()


def resolvable_prefixes() -> set[str]:
    return OBO_XREF_PREFIXES | declared_prefixes()

# Columns whose values may be either a CURIE or a term label (ROBOT's ``SC %``
# resolves both).
LABEL_OR_CURIE_COLUMNS = ("Category", "Parents")

# Declared ``C <property> some %``: the value is the filler of an OWL restriction,
# so it must name a class. Checked for resolution like a term reference, but it is
# not a parent -- a term with only this filled in is still an orphan.
CLASS_EXPRESSION_COLUMNS = ("involves_chemicals", "part_ofs", "has_parts")

# Of those, the columns that generalise over the filler's subclasses. ``part_ofs``
# and ``has_parts`` are not: their fillers are specific wholes or parts, which need
# no subclasses.
GENERALISING_RESTRICTION_COLUMNS = ("involves_chemicals",)

# ``part of`` and ``has part`` are transitive, so a loop in either says each term is
# a part of itself.
MEREOLOGY_COLUMNS = ("part_ofs", "has_parts")

# Terms legitimately without a parent: the two roots and the properties. Variable
# heads the 0xxxxxx block and Concept heads the 8xxxxxx block (issue #64).
ROOTLESS_IDS = {"BERVO:0000000", "BERVO:8000232"} | MNEMONIC_IDS | EXTERNAL_PROPERTY_IDS

# Obsolete terms keep their row and ID but leave the hierarchy, so a label with
# this prefix is not an orphan either.
OBSOLETE_PREFIX = "obsolete "


def cell(row: list[str], col: int | None) -> str:
    """The stripped value at ``col``, or "" when the row is short or the column absent."""
    if col is None or col >= len(row):
        return ""
    return row[col].strip()


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, row: int | None, msg: str) -> None:
        self.errors.append(_locate(row, msg))

    def warn(self, row: int | None, msg: str) -> None:
        self.warnings.append(_locate(row, msg))


def _locate(row: int | None, msg: str) -> str:
    return f"row {row}: {msg}" if row is not None else msg


def _is_placeholder(token: str) -> bool:
    return token.casefold() in NULL_TOKENS


def _tokens(value: str) -> list[str]:
    """Split a ROBOT ``SPLIT=|`` cell into non-empty tokens, placeholders included."""
    return [tok.strip() for tok in value.split("|") if tok.strip()]


def _split(value: str) -> list[str]:
    """Split a ROBOT ``SPLIT=|`` cell into meaningful tokens, dropping placeholders."""
    return [tok.strip() for tok in value.split("|") if not _is_placeholder(tok.strip())]


def _cycles(edges: dict[str, list[str]]) -> list[list[str]]:
    """Each cycle in a directed graph, found once, by depth-first search."""
    cycles: list[list[str]] = []
    done: set[str] = set()

    def visit(node: str, path: list[str]) -> None:
        if node in path:
            cycles.append(path[path.index(node):])
        elif node not in done:
            for successor in edges.get(node, []):
                visit(successor, [*path, node])
            done.add(node)

    for start in sorted(edges):
        visit(start, [])
    return cycles


def _ancestors(edges: dict[str, list[str]], node: str) -> set[str]:
    """Everything reachable from ``node``, not counting ``node`` unless a cycle returns to it."""
    seen: set[str] = set()
    stack = list(edges.get(node, []))
    while stack:
        current = stack.pop()
        if current not in seen:
            seen.add(current)
            stack.extend(edges.get(current, []))
    return seen


def read_template(path: Path) -> tuple[list[str], list[str], list[list[str]]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    if len(rows) < 3:
        raise ValueError(f"{path} has {len(rows)} rows; expected a header row, a ROBOT type row, and data")
    return rows[0], rows[1], rows[2:]


def validate(
    path: Path,
    *,
    verbose: bool = False,
    retired_ids_path: Path | None = None,
) -> Report:
    report = Report()
    header, types, data = read_template(path)
    width = len(header)
    index = {name: i for i, name in enumerate(header)}
    retired_ids = load_retired_ids(
        retired_ids_path if retired_ids_path is not None else path.parent / DEFAULT_RETIRED.name,
        must_exist=retired_ids_path is not None,
    )
    idranges_path = path.parent / DEFAULT_IDRANGES_NAME
    if idranges_path.exists():
        id_prefix, id_ranges, unparsed_blocks = load_id_ranges(idranges_path)
        if id_prefix is None:
            report.error(
                None,
                f"{idranges_path.name} declares no idprefix; expected {EXPECTED_ID_PREFIX!r}",
            )
        elif id_prefix != EXPECTED_ID_PREFIX:
            report.error(
                None,
                f"{idranges_path.name} declares idprefix {id_prefix!r}; "
                f"expected {EXPECTED_ID_PREFIX!r}",
            )
        for block_name in unparsed_blocks:
            report.error(
                None,
                f"{idranges_path.name} has unparseable xsd:integer facet in {block_name}",
            )
        if not id_ranges:
            report.error(None, f"{idranges_path.name} declares no numeric ID ranges")
    else:
        id_ranges = [
            (block * 1_000_000, (block + 1) * 1_000_000 - 1, kind)
            for block, kind in sorted(ID_BLOCKS.items())
        ]

    if len(types) != width:
        report.error(2, f"ROBOT type row has {len(types)} fields but the header has {width}")

    for required in ("ID", "Label (description)", "Type", *LABEL_OR_CURIE_COLUMNS):
        if required not in index:
            report.error(1, f"required column {required!r} is missing from the header")
    if report.errors:
        # Without a trustworthy header the row-level checks would be noise.
        return report

    id_col = index["ID"]
    label_col = index["Label (description)"]
    type_col = index["Type"]

    # --- Pass 1: shape, identity, and the term index the later passes need. ---
    ids: dict[str, int] = {}
    labels: dict[str, int] = {}
    # normalised label (alphanumeric only, lowercased) -> (first_line, first_label)
    norm_labels: dict[str, tuple[int, str]] = {}
    # Same index restricted to live rows, for near-duplicate edit-distance warnings (#52).
    live_norm_labels: dict[str, tuple[int, str]] = {}
    known_labels: set[str] = set()
    # casefolded label -> canonical spelling, for "did you mean" hints.
    folded_labels: dict[str, str] = {}
    type_styles: dict[str, int] = defaultdict(int)
    # IDs and labels of obsoleted terms: nothing live should point at them.
    obsolete_terms: set[str] = set()
    # label -> ID, so a parent or filler given either way lands on one term.
    label_ids: dict[str, str] = {}
    # Every Category/Parents token on a live row, i.e. every class that has a child.
    parent_tokens: set[str] = set()

    for offset, row in enumerate(data):
        line = FIRST_DATA_ROW + offset

        if len(row) != width:
            extra = row[width:]
            if len(row) > width and all(cell.strip() == "" for cell in extra):
                report.error(
                    line,
                    f"has {len(row)} fields but the header has {width}; "
                    f"{len(extra)} trailing empty field(s). Run 'just fix-template' to trim.",
                )
            else:
                report.error(line, f"has {len(row)} fields but the header has {width}")

        term_id = cell(row, id_col)
        label = cell(row, label_col)
        if label.casefold().startswith(OBSOLETE_PREFIX):
            obsolete_terms.add(term_id)
            obsolete_terms.add(label)

        if not term_id:
            report.error(line, "has no ID")
        elif term_id in ids:
            report.error(line, f"duplicate ID {term_id} (first seen on row {ids[term_id]})")
        else:
            ids[term_id] = line
            if term_id in retired_ids:
                reason = retired_ids[term_id]
                detail = f" ({reason})" if reason else ""
                report.error(line, f"retired ID {term_id} must not be reused{detail}")
            if not NUMERIC_ID.match(term_id) and term_id not in MNEMONIC_IDS | EXTERNAL_PROPERTY_IDS:
                report.error(
                    line,
                    f"ID {term_id!r} is neither a 7-digit BERVO CURIE nor a known property ID",
                )
            elif NUMERIC_ID.match(term_id):
                num = int(term_id.split(":")[1])
                if id_ranges and not any(lo <= num <= hi for lo, hi, _ in id_ranges):
                    desc = ", ".join(f"{lo:07d}-{hi:07d}={kind}" for lo, hi, kind in id_ranges)
                    report.warn(
                        line,
                        f"ID {term_id} falls outside the allocated blocks ({desc})",
                    )

        if not label:
            report.error(line, f"{term_id or '<no ID>'} has no label")
        else:
            key = label.casefold()
            norm_key = _normalise_label(label)
            if key in labels:
                report.error(line, f"duplicate label {label!r} (first seen on row {labels[key]})")
            else:
                labels[key] = line
                if norm_key:
                    if norm_key in norm_labels:
                        first_line, first_label = norm_labels[norm_key]
                        report.error(
                            line,
                            f"normalised duplicate label {label!r} collides with "
                            f"{first_label!r} (first seen on row {first_line})",
                        )
                    else:
                        norm_labels[norm_key] = (line, label)
                        if not label.casefold().startswith(OBSOLETE_PREFIX):
                            live_norm_labels[norm_key] = (line, label)
            known_labels.add(label)
            folded_labels.setdefault(key, label)
            if term_id:
                label_ids[label] = term_id
        if term_id not in obsolete_terms:
            for column in LABEL_OR_CURIE_COLUMNS:
                col = index.get(column)
                if col is not None and col < len(row):
                    parent_tokens.update(_split(row[col]))

        units_col = index.get(UNITS_COLUMN)
        if units_col is not None:
            for token in cell(row, units_col).split("|"):
                if token.strip() in ("", UNITS_NO_UNIT):
                    continue
                for problem in unit_problems(token):
                    report.error(line, f"{term_id}.{UNITS_COLUMN}: {problem}")

        term_type = cell(row, type_col)
        if not term_type:
            report.warn(line, f"{term_id} has no Type; ROBOT will default it to owl:Class")
        elif term_type not in VALID_TYPES:
            report.error(line, f"{term_id} has unrecognised Type {term_type!r}")
        else:
            type_styles[term_type] += 1

    if {"Class", "owl:Class"} <= type_styles.keys():
        report.warn(
            None,
            f"Type column mixes 'Class' ({type_styles['Class']} rows) and "
            f"'owl:Class' ({type_styles['owl:Class']} rows); prefer one spelling",
        )

    _check_near_duplicate_labels(live_norm_labels, report)

    # --- Pass 2: referential integrity, now that every term is known. ---
    xref_prefixes: Counter = Counter()
    # (column, filler) -> rows carrying it, for the inert-filler check below.
    fillers: dict[tuple[str, str], list[int]] = defaultdict(list)
    # column -> [(line, term_id), ...] for self-referential relationship cells.
    self_refs: dict[str, list[tuple[int, str]]] = defaultdict(list)
    mereology_edges: dict[str, dict[str, list[str]]] = {
        col: defaultdict(list) for col in MEREOLOGY_COLUMNS
    }
    mereology_lines: dict[str, dict[str, int]] = {
        col: {} for col in MEREOLOGY_COLUMNS
    }
    parent_edges: dict[str, list[str]] = defaultdict(list)

    for offset, row in enumerate(data):
        line = FIRST_DATA_ROW + offset
        term_id = cell(row, id_col)
        obsolete = cell(row, label_col).casefold().startswith(OBSOLETE_PREFIX)
        relationships: list[str] = []

        for column in TERM_REF_COLUMNS:
            col = index.get(column)
            if col is None or col >= len(row):
                continue
            for token in _tokens(row[col]):
                # Placeholders are rejected in every IRI-valued column, never skipped.
                if _is_placeholder(token):
                    # Each value becomes an IRI, so `NA` is emitted as a broken
                    # relative IRI (#44). It was a bulk default, not a curator's
                    # decision, and was removed in #127; an empty cell says the same.
                    report.error(
                        line,
                        f"{term_id}.{column} cannot be {token!r}; leave it empty instead",
                    )
                    continue
                if token in (term_id, cell(row, label_col)):
                    self_refs[column].append((line, term_id))
                if column != REPLACED_BY_COLUMN:
                    relationships.append(column)
                if token in obsolete_terms:
                    if column == REPLACED_BY_COLUMN:
                        report.warn(
                            line,
                            f"{term_id}.{column} points at obsolete term {token!r}; "
                            f"point it at that term's live successor instead",
                        )
                    else:
                        # An annotation pointing at a deprecated class still resolves,
                        # so ROBOT emits it without complaint. Say so here.
                        report.warn(line, f"{term_id}.{column} references obsolete term {token!r}")
                if token.startswith("BERVO:"):
                    # A CURIE that does not exist is unambiguously wrong.
                    if token not in ids:
                        report.error(line, f"{term_id}.{column} references unknown term {token}")
                elif token not in known_labels:
                    # A label that does not resolve is usually a typo, but the
                    # backlog predates this check, so it is a warning.
                    hint = folded_labels.get(token.casefold())
                    suggestion = f"; did you mean {hint!r}?" if hint else ""
                    report.warn(
                        line,
                        f"{term_id}.{column} references {token!r}, which is not a term label{suggestion}",
                    )

        col = index.get(XREF_COLUMN)
        if col is not None and col < len(row):
            for token in _tokens(row[col]):
                if _is_placeholder(token):
                    report.error(
                        line,
                        f"{term_id}.{XREF_COLUMN} cannot be {token!r}; leave it empty instead",
                    )
                    continue
                if token.startswith(("http://", "https://")):
                    continue  # already an absolute IRI; nothing to expand
                match = CURIE.match(token)
                if not match:
                    report.error(
                        line,
                        f"{term_id}.{XREF_COLUMN} value {token!r} is not a CURIE; "
                        f"it would be emitted as a meaningless relative IRI",
                    )
                else:
                    xref_prefixes[match.group(1)] += 1

        for column in CLASS_EXPRESSION_COLUMNS:
            col = index.get(column)
            if col is None or col >= len(row):
                continue
            for token in _tokens(row[col]):
                if _is_placeholder(token):
                    report.error(
                        line,
                        f"{term_id}.{column} is a restriction filler and cannot be "
                        f"{token!r}; leave it empty instead",
                    )
                    continue
                # These columns emit logical axioms: an obsolete row that keeps
                # one still constrains inference, so it counts as a relationship.
                relationships.append(column)
                if token in (term_id, cell(row, label_col)):
                    report.error(line, f"{term_id}.{column} names the term itself")
                elif token in obsolete_terms:
                    report.error(
                        line,
                        f"{term_id}.{column} restriction filler {token!r} is an obsolete term",
                    )
                elif token not in ids and token not in known_labels:
                    hint = folded_labels.get(token.casefold())
                    suggestion = f"; did you mean {hint!r}?" if hint else ""
                    report.error(
                        line,
                        f"{term_id}.{column} restriction filler {token!r} is not a class"
                        f"{suggestion}",
                    )
                else:
                    if column in MEREOLOGY_COLUMNS:
                        mereology_edges[column][term_id].append(label_ids.get(token, token))
                        mereology_lines[column][term_id] = line
                    if not obsolete and column in GENERALISING_RESTRICTION_COLUMNS:
                        fillers[(column, token)].append(line)

        parented = False
        for column in LABEL_OR_CURIE_COLUMNS:
            col = index.get(column)
            if col is None or col >= len(row):
                continue
            for token in _tokens(row[col]):
                if _is_placeholder(token):
                    # SC %: a placeholder would be emitted as a superclass.
                    report.error(
                        line,
                        f"{term_id}.{column} cannot be {token!r}; leave it empty instead",
                    )
                    continue
                parented = True
                parent_edges[term_id].append(label_ids.get(token, token))
                if token in obsolete_terms:
                    # A live class under a deprecated parent inherits from a corpse.
                    report.error(line, f"{term_id}.{column} names obsolete term {token!r} as a parent")
                elif token not in ids and token not in known_labels:
                    report.error(
                        line,
                        f"{term_id}.{column} references {token!r}, which is neither a BERVO ID nor a term label",
                    )

        col = index.get(OBSOLETE_COLUMN)
        if col is not None:
            flagged = cell(row, col).casefold() == "true"
            if obsolete and not flagged:
                report.error(
                    line,
                    f"{term_id} has an '{OBSOLETE_PREFIX.strip()}' label prefix but "
                    f"{OBSOLETE_COLUMN} is not 'true'",
                )
            elif flagged and not obsolete:
                report.error(
                    line,
                    f"{term_id} has {OBSOLETE_COLUMN}=true but its label lacks the "
                    f"'{OBSOLETE_PREFIX}' prefix",
                )
            if obsolete and parented:
                report.warn(line, f"{term_id} is obsolete but still has a Category or Parents")
            if obsolete and relationships:
                columns = ", ".join(sorted(set(relationships)))
                report.warn(
                    line,
                    f"{term_id} is obsolete but still carries relationships "
                    f"({columns}); leave {columns} empty",
                )
        if not parented and not obsolete and term_id not in ROOTLESS_IDS:
            report.warn(line, f"{term_id} has no Category and no Parents; it will be an orphan class")

    reported_cycle_sets: set[frozenset[str]] = set()
    for column in MEREOLOGY_COLUMNS:
        edges = mereology_edges[column]
        lines_by_term = mereology_lines[column]
        for cycle in _cycles(edges):
            reported_cycle_sets.add(frozenset(cycle))
            report.error(
                lines_by_term[cycle[0]],
                f"{column} forms a cycle: {' -> '.join([*cycle, cycle[0]])}",
            )

        # A term is usually a kind of a thing or a part of it, not both. Only a warning:
        # hierarchy repairs (issues #215, #237) can pass through this state.
        for term_id, targets in sorted(edges.items()):
            ancestors = _ancestors(parent_edges, term_id)
            for target in targets:
                if target in ancestors:
                    relation = "an ancestor"
                elif term_id in _ancestors(parent_edges, target):
                    relation = "a descendant"
                else:
                    continue
                report.warn(
                    lines_by_term[term_id],
                    f"{term_id}.{column} names {target}, which is also {relation} of the "
                    f"term in Category/Parents; a term is usually a kind or a part, not both",
                )

    # Because part_of (BFO:0000050) and has_part (BFO:0000051) are transitive inverses,
    # their edges live in one whole -> part graph; check for same-row contradictions and
    # mixed-column cycles across both columns.
    part_of_edges = mereology_edges["part_ofs"]
    has_part_edges = mereology_edges["has_parts"]
    combined_whole_to_part: dict[str, list[str]] = defaultdict(list)
    combined_lines: dict[str, int] = {}
    for term_id, parts in has_part_edges.items():
        combined_whole_to_part[term_id].extend(parts)
        combined_lines.setdefault(term_id, mereology_lines["has_parts"][term_id])
    for term_id, wholes in part_of_edges.items():
        overlap = set(wholes) & set(has_part_edges.get(term_id, ()))
        for filler in sorted(overlap):
            report.error(
                mereology_lines["part_ofs"][term_id],
                f"{term_id} names {filler} in both part_ofs and has_parts",
            )
            reported_cycle_sets.add(frozenset((term_id, filler)))
        for whole in wholes:
            combined_whole_to_part[whole].append(term_id)
            combined_lines.setdefault(whole, mereology_lines["part_ofs"][term_id])
    for cycle in _cycles(combined_whole_to_part):
        if frozenset(cycle) in reported_cycle_sets:
            continue
        report.error(
            combined_lines[cycle[0]],
            f"part_ofs/has_parts forms a mixed mereology cycle: {' -> '.join([*cycle, cycle[0]])}",
        )

    # A `some X` restriction only says something when X has subclasses; with
    # none, a reasoner learns nothing from it (issue #56). One warning per
    # filler, since the same class fills every row that uses the column.
    parent_ids = {label_ids.get(tok, tok) for tok in parent_tokens}
    for (column, token), lines in sorted(fillers.items()):
        if label_ids.get(token, token) not in parent_ids:
            report.warn(
                lines[0],
                f"{column} filler {token!r} has no subclasses, so the restriction on "
                f"{len(lines)} row(s) generalises nothing; give {token!r} the classes it "
                f"is meant to cover",
            )

    if UNITS_COLUMN in index and ucum_parser() is None:
        report.warn(
            None,
            f"ucumvert is not installed, so {UNITS_COLUMN} is checked only against BERVO's "
            f"own unit rules, not the full UCUM grammar. Install it with 'just setup'.",
        )

    # One warning per undeclared prefix rather than per row: 275 identical
    # warnings would bury everything else.
    resolvable = resolvable_prefixes()
    for prefix, count in sorted(xref_prefixes.items()):
        if prefix not in resolvable:
            report.warn(
                None,
                f"{count} {XREF_COLUMN} value(s) use the prefix {prefix!r}, which ROBOT "
                f"cannot expand; they are emitted as unexpanded CURIEs. Declare it with "
                f"--add-prefix in src/ontology/bervo.Makefile.",
            )

    # One summary warning per column when a backlog exists so per-row noise
    # does not bury new warnings; pass --verbose for per-row detail.
    for column, entries in sorted(self_refs.items()):
        if verbose or len(entries) == 1:
            for line, term_id in entries:
                report.warn(line, f"{term_id}.{column} names the term itself")
        else:
            first_line, first_id = entries[0]
            report.warn(
                first_line,
                f"{len(entries)} row(s) name themselves in {column} "
                f"(first: {first_id}; pass --verbose to list all)",
            )

    return report


def detect_line_terminator(path: Path) -> str:
    """Return the file's dominant line terminator so --fix does not rewrite every line."""
    blob = path.read_bytes()
    return "\r\n" if blob.count(b"\r\n") > blob.count(b"\n") - blob.count(b"\r\n") else "\n"


def fix(path: Path) -> int:
    """Normalise every row to the header width. Returns the number of rows changed."""
    header, types, data = read_template(path)
    width = len(header)
    rows = [header, types, *data]
    terminator = detect_line_terminator(path)
    changed = 0

    for i, row in enumerate(rows):
        if len(row) == width:
            continue
        if len(row) > width and all(cell.strip() == "" for cell in row[width:]):
            rows[i] = row[:width]
        elif len(row) < width:
            rows[i] = row + [""] * (width - len(row))
        else:
            # Non-empty overflow is a data question, not a formatting one.
            continue
        changed += 1

    if changed:
        with path.open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle, lineterminator=terminator).writerows(rows)
    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("template", nargs="?", type=Path, default=DEFAULT_TEMPLATE,
                        help="path to bervo-src.csv (default: the repo's template)")
    parser.add_argument("--fix", action="store_true",
                        help="normalise row widths in place, then re-validate")
    parser.add_argument("--strict", action="store_true",
                        help="treat warnings as errors")
    parser.add_argument("--quiet", action="store_true",
                        help="print only the summary line")
    parser.add_argument("--verbose", action="store_true",
                        help="list every per-row self-reference warning")
    parser.add_argument("--retired", type=Path, default=None,
                        help="path to bervo-retired-ids.tsv (default: sibling of template)")
    args = parser.parse_args(argv)

    if not args.template.exists():
        print(f"error: {args.template} does not exist", file=sys.stderr)
        return 2

    if args.fix:
        changed = fix(args.template)
        print(f"fixed row width on {changed} row(s)")

    try:
        report = validate(args.template, verbose=args.verbose, retired_ids_path=args.retired)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if not args.quiet:
        for message in report.errors:
            print(f"ERROR {message}")
        for message in report.warnings:
            print(f"warn  {message}")

    failed = bool(report.errors) or (args.strict and bool(report.warnings))
    print(
        f"{args.template.name}: {len(report.errors)} error(s), {len(report.warnings)} warning(s)"
        f" -- {'FAIL' if failed else 'OK'}"
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
