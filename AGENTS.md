# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex, Copilot, Goose) working in the BERVO
repository. `CLAUDE.md`, `.github/copilot-instructions.md`, and `.goosehints` are symlinks
to this file — edit this file, not the symlinks.

## Project overview

**BERVO** (Biological and Environmental Research Variable Ontology, formerly the EcoSIM
Ontology) is an OBO-style ontology of variables and supporting concepts for earth-systems
and environmental modelling. It began as a catalogue of EcoSIM model parameters and has
grown to cover measurement contexts, units, qualifiers, and attributes.

It is built with the [Ontology Development Kit](https://github.com/INCATools/ontology-development-kit)
(ODK v1.6) and released as OWL, OBO, and JSON.

- Browse: <https://bioportal.bioontology.org/ontologies/BERVO>
- Issues: <https://github.com/bioepic-data/bervo/issues>
- Term IRIs use the `https://w3id.org/bervo/BERVO_` base with the `BERVO:` CURIE prefix.

## The one rule that matters most

**`src/ontology/bervo-src.csv` is the source of truth for BERVO terms.** It is a ROBOT
template. Nearly every other ontology file in this repository is generated from it.

Never hand-edit these — your changes will be silently overwritten on the next build:

| Path | Generated from |
| --- | --- |
| `src/ontology/components/bervo-src.owl` | `bervo-src.csv` via `robot template` |
| `bervo.owl`, `bervo.obo`, `bervo.json` | ODK release pipeline |
| `bervo-full.owl`, `bervo-full.obo`, `bervo-full.json` | ODK release pipeline |
| `src/ontology/bervo.owl`/`.obo`/`.json` (transient, produced during a release) | ODK release pipeline |
| `docs/assets/data/bervo-browser.json` | `src/scripts/generate_browser_data.py` |
| `docs/ameriflux-alignment.md` | `src/scripts/generate_ameriflux_doc.py` (`just ameriflux-doc`), from `bervo-src.csv` and `src/scripts/ameriflux/` |
| `src/scripts/try/try_alignment.tsv` | `src/scripts/build_try_alignment.py` (`just try-doc`), from `src/scripts/try/try_traits.csv` |
| `docs/try-alignment.md` | `src/scripts/generate_try_doc.py` (`just try-doc`), from `src/scripts/try/try_alignment.tsv` and `bervo-src.csv` |
| `site/` | `mkdocs build` |

Files that **are** hand-edited:

- `src/ontology/bervo-src.csv` — all term content
- `src/ontology/bervo-retired-ids.tsv` — retired IDs that must never be reused (checked by `just validate` and skipped by `just next-id`)
- `src/ontology/bervo-edit.owl` — the ODK edit file (axioms not expressible in the template)
- `src/ontology/bervo-annotations.ttl` — ontology-level annotations
- `src/ontology/bervo-odk.yaml` — ODK configuration
- `src/sparql/*.sparql` — QC queries
- Anything under `docs/` except `docs/assets/data/`, `docs/ameriflux-alignment.md` and
  `docs/try-alignment.md`. The AmeriFlux page's prose lives in
  `src/scripts/ameriflux/page_template.md`, and its tables come from the AmeriFlux notes in
  the `Comment` column; `tests/test_ameriflux_doc.py` fails if it is stale.
- `src/scripts/essdive/surveyed_datasets.tsv` — cumulative registry of ESS-DIVE DOIs already sampled or skipped in TROWEL alignment surveys; exclude listed DOIs when drawing new ESS-DIVE samples and append newly processed/skipped DOIs here.
- `src/scripts/build_try_alignment.py` — the TRY trait map's rules and hand-curated rows
  (issue #27); it writes `src/scripts/try/try_alignment.tsv`. The TRY page is built from
  that and from its prose in `src/scripts/try/page_template.md`;
  `tests/test_try_alignment.py` fails if the map or the page is stale, or if the map and
  the `TRY trait` sentences in `Comment` disagree.

The Google Sheet linked from the README is a **collaboration artefact only**. It is not
authoritative and must not be used as a build input. Propose changes here, via a branch
and pull request.

## Commands

Everything is exposed through `just` (see `justfile`); `just --list` shows the full set.

```bash
just setup             # install the validator's Python packages (ucumvert), once
just validate          # structural checks on bervo-src.csv -- run this after every edit
just fix-template      # normalise row widths in bervo-src.csv, then re-validate
just test              # validator + Makefile integration tests
just build             # rebuild components/bervo-src.owl from the CSV
just browser-data      # regenerate the docs browser JSON
just ameriflux-doc     # regenerate docs/ameriflux-alignment.md
just try-doc           # rebuild the TRY alignment map, then docs/try-alignment.md
just qc                # full ODK QC suite (needs Docker; slow)
just docs              # build the mkdocs site locally
just stats             # term counts by ID block/category and cross-reference counts by prefix
```

The underlying commands, if you need them directly:

```bash
python3 src/scripts/validate_bervo_src.py           # validator
cd src/ontology && make components/bervo-src.owl    # component build (needs robot)
cd src/ontology && make browser_data
cd src/ontology && make test IMP=false PAT=false MIR=false   # ODK QC, inside odkfull
cd src/ontology && sh run.sh make test              # same, wrapped in Docker
```

`robot` must be on `PATH` for a local component build. If it is not, use `sh run.sh make …`
from `src/ontology/`, which runs the ODK Docker image (`obolibrary/odkfull:v1.6`).

## The template contract

`bervo-src.csv` has a two-row header:

1. **Row 1** — human-readable column names (`ID`, `Label (description)`, `Category`, …).
2. **Row 2** — the ROBOT template string for each column (`ID`, `LABEL`, `SC %`,
   `A IAO:0000115`, `TYPE`, `AI BERVO:Attribute SPLIT=|`, …).

Data starts on **row 3**. Both header rows must be preserved verbatim; changing a row-2
template string changes the axioms ROBOT emits for the entire column.

Columns that carry ontology semantics:

| Column | ROBOT template | Meaning |
| --- | --- | --- |
| `ID` | `ID` | The term's CURIE |
| `Label (description)` | `LABEL` | `rdfs:label`; must be unique across the ontology |
| `Category` | `SC %` | Parent class, given as a **label** or an ID. This is the main hierarchy driver. |
| `Parents` | `SC % SPLIT=\|` | Additional parents |
| `Definition` | `A IAO:0000115` | Textual definition |
| `Type` | `TYPE` | `Class`, `owl:AnnotationProperty`, or `owl:ObjectProperty` |
| `Exact Synonyms` / `Related Synonyms` | `A oio:hasExactSynonym SPLIT=\|` / `A oio:hasRelatedSynonym SPLIT=\|` | Multi-valued synonyms |
| `has_units`, `qualifiers`, `attributes`, `measured_ins`, `measurement_ofs`, `contexts`, `value_types` | `A`/`AI BERVO:…` | References to other BERVO terms, `SPLIT=\|` |
| `involves_chemicals` | `C BERVO:involves_chemicals some % SPLIT=\|` | An OWL **existential restriction**, not an annotation. Each filler must name a class; `NA` is an error, so leave it empty when it does not apply. See "Variables that involve a set of chemicals" in the `bervo-terms` skill. |
| `part_ofs` | `C BFO:0000050 some % SPLIT=\|` | Also an **existential restriction**: the term is part of some instance of each filler, which names the whole. Filled on the part's row, so a part may be absent from a given whole. See "Parts and wholes" in the `bervo-terms` skill. |
| `has_parts` | `C BFO:0000051 some % SPLIT=\|` | The inverse **existential restriction** (`has part`): every instance of the term has some instance of each filler as a part. Filled on the whole's row — used for chemical composition of compounds, ions, minerals, and chemical pools (issue #60). See "Parts and wholes" in the `bervo-terms` skill. |
| `obsolete` | `AT owl:deprecated^^xsd:boolean` | `true` on an obsoleted term, empty otherwise. Must agree with the `obsolete ` label prefix; the validator errors when they disagree. |
| `replaced_by` | `AI IAO:0100001` | The ID of the term that supersedes an obsoleted one. Must name an existing term. |

Remaining columns are provenance and curation bookkeeping. Two of them matter more than
that sounds: **`EcoSIM Variable Name` and `File Name` are populated on 1,757 of 5,879 terms
(30%)**, recording the model parameter and source file a term came from. `just find`
searches both, so a request phrased in model terms (`just find "Eco_NetRad_col"`) resolves
directly, and a term's EcoSIM source file predicts its `Category` for 34 of the 36 files.
See the "EcoSIM provenance" section of the `bervo-terms` skill.

`EcoSIM Other Names` is populated on zero rows.

### `has_units`

`has_units` is the one column in that group that holds a **literal** string rather than a
reference to a term. The string is **UCUM** (<https://ucum.org/ucum>), case-sensitive,
and nothing else (issues #14, #88). BERVO does not define its own units and does not map
them to a unit ontology. `docs/units.md` records the conversion and the full mapping.

A cell takes one of three kinds of value:

| Value | Means | Use it for |
| --- | --- | --- |
| a UCUM unit (`m2.h-1`, `g.h-1/{grid}`, `g{N}.g-1{C}`) | the variable has this unit | anything with a dimension |
| `1` | a number with no dimension (UCUM's unity) | fractions, ratios of like quantities, counts, trigonometric values, indices |
| `NA` | no unit applies, because the variable has no numeric magnitude | categorical variables, flags, identifiers, dates, and the abstract grouping terms in the `0xxxxxx` block |

Concepts (`8xxxxxx`) and grouping classes (`9xxxxxx`) are not variables, so they all take
`NA`. `NONE`, the old spelling of `1`, is an error now.

How BERVO writes UCUM:

- **Exponents, joined by `.`**: `umol.m-2.s-1`, not `umol/m2/s`.
- **Once a `/` appears, no `.` may follow it** outside parentheses: `g.h-1/{grid}`, and
  `umol.L-1/(umol.mol-1)` for a ratio of two compound units. UCUM reads `/` and `.` left
  to right, so `g/{grid}.h` means grams times hours per grid cell. The validator
  enforces exactly this rule.
- **EcoSIM's `d-2` is `/{grid}`.** In EcoSIM, `d-2` marks a total for a grid cell, not an
  amount per square metre. In UCUM, `d` is the day, so `g.d-2` is valid UCUM for grams
  per day squared. The validator rejects `d` with any exponent but 1 or -1. `t-1`, per
  time step, is `/{step}`, and `p-1`, per plant, is `/{plant}`.
- **A substance is an annotation on the unit it qualifies**: `g{C}.m-3`,
  `m3{H2O}.h-1/{grid}`, `g{N}.g-1{C}`. An annotation follows any exponent: `g-1{C}`,
  never `g{C}-1`. Annotations are unity to a converter; they carry meaning only for
  readers.
- **Atoms that differ from habit**: `Cel` for degrees Celsius, `K-1` for "per degree
  Celsius" (a Celsius degree cannot take an exponent), `deg` for angles, `har` for
  hectare, `t` for tonne, `a` for year, `umol.L-1` for micromolar, `[ppm]` for parts
  per million.

`1` on a categorical variable is wrong: it claims the value is a dimensionless number
when it is a label. `NA` on a fraction is wrong for the mirror reason. A `g{N}.g-1{C}` mass
ratio is dimensionless but the ontology writes the unit out, because the two masses are
of different elements and the annotations say so; a ratio of like quantities, such as a
length to a width, takes `1`.

The validator checks the syntax: the full UCUM grammar when `ucumvert` is installed
(`just setup` installs it; CI does too), and BERVO's own rules
above in any case. **It cannot check meaning.** `MJ.h-1/{grid}` on a variable that is
really a water transfer is valid UCUM and still wrong. Only reading the row finds it.

Conventions:

- Multi-valued cells are separated by `|` with no surrounding spaces.
- In the term-reference columns (`qualifiers`, `attributes`, `measured_ins`,
  `measurement_ofs`, `contexts`, `value_types`, `replaced_by`) and in
  `involves_chemicals`, `part_ofs`, and `has_parts`, leave a cell **empty** when no value applies. `NA` there is an
  error: ROBOT turns each value into an IRI, so `NA` became a broken relative IRI, and
  most of the old `NA`s were a bulk default rather than a curator's decision (issue
  #127). An empty cell does not record whether anyone has reviewed the row.
  `has_units` is the exception: there `NA` is a real value, "no unit applies".
- Every row must have exactly as many fields as the header. Rows appended from a
  spreadsheet export often pick up trailing commas — `just fix-template` trims them.
- The file uses **CRLF** line endings. Preserve them; a whole-file re-encoding turns a
  three-row change into a 2,000-row diff and destroys `git blame`.

### Variables are method-agnostic

**BERVO variables are method-agnostic unless stated otherwise** (settled in issue #78). A
variable term names the physical, chemical, or biological quantity itself — not how a
value was obtained. `Air temperature` (`BERVO:0001370`) refers to the same variable
whether it is a parameter in a model, a direct observation from a thermometer, or a value
written in a lab notebook with no context about how it was obtained.

- **Do not split variables by observation vs. model provenance.** Field campaigns,
  models, and lab datasets map onto the same variable term. For example, both CHESS's
  `L_2200` optical-analyser column and EcoSIM's `tlai_day_pft` model output map to
  `Canopy leaf area index` (`BERVO:0001879`); instrument/model/run provenance belongs in
  the dataset's own metadata (e.g., ODM2 `MethodTypeCV` or ESS-DIVE method fields), not in
  the BERVO term or as a default `Observed` or modelled qualifier (no `Modelled` term
  exists in `bervo-src.csv`).
- **BERVO models methods as concepts, not on variables.** `Method` (`BERVO:8000303`, 45
  descendants such as `X-ray diffraction` `BERVO:8000911` and `Grab sampling`
  `BERVO:8000970`) provides method concepts for datasets to reference in metadata;
  variables are never restricted by them.
- **Provenance columns on the row are not method restrictions.** `EcoSIM Variable Name`,
  `File Name`, and `Definition Source` record where a BERVO term was catalogued from,
  not that the term applies only to model runs.
- **Explicit estimation/status concepts are available for dataset use.** `Gap-filled`
  (`BERVO:8001086`, for AmeriFlux `_F` gap-filled series) and its complement `Observed`
  (`BERVO:8000483`, `COMO:0000462`) exist as `Concept` terms available for
  qualifier/dataset use (not yet referenced on any row in `bervo-src.csv`). A variable
  restricts the method only when its definition genuinely defines a method-specific
  quantity (such as `DRIFTS stability index` `BERVO:0003368`); `Measured wind speed`
  (`BERVO:0001372`, named to distinguish the variable from the `Wind speed` concept
  `BERVO:8000278`) and the four `Measurement of …` variables (`BERVO:0000683`,
  `BERVO:0000684`, `BERVO:0001066`, `BERVO:0001350`) are label disambiguations/legacy
  names rather than method-restricted terms or a pattern to copy.

### Variables do not say how many organisms they describe

**Organism-level variables are in scope, and BERVO does not distinguish one organism from
many** (settled in issue #347). `Cell width` (`BERVO:0004404`) covers the width of a single
cell and that of a whole population of cells. Using a BERVO term says which quantity a value
is for, whether measured, observed or modelled, and not how many organisms are behind it.

- **Do not split a variable by whether its value is for one organism or summarises many**,
  and do not word a definition or `Comment` so that it excludes either.
- **A different quantity is still a separate term.** A total, a count or an amount per unit
  area is not a summary of individual values: `Individual leaf area` (`BERVO:0002368`) and
  `Canopy leaf area` (`BERVO:0000692`) are rightly two terms.
- **The statistic is for whoever uses the term to state**, with a qualifier such as `Mean`
  (`BERVO:8000259`) or `Maximum` (`BERVO:8000253`).

## ID allocation

Numeric IDs are 7 digits, allocated in blocks by term kind:

| Block | Range | Kind | Approx. count |
| --- | --- | --- | --- |
| `0xxxxxx` | `BERVO:0000000`–`BERVO:0999999` | Variables (the core parameter terms) | ~4,290 |
| `8xxxxxx` | `BERVO:8000000`–`BERVO:8999999` | Concepts (units, qualifiers, attributes, contexts) | ~1,520 |
| `9xxxxxx` | `BERVO:9000000`–`BERVO:9999999` | Grouping classes | ~53 |

A grouping of concepts takes an `8xxxxxx` ID, like the concepts it groups: `Mineral`
(`BERVO:8000720`), `Ratio` (`BERVO:8000245`), and the soil classification groupings
`WRB reference soil group` (`BERVO:8000982`) and `USDA soil order` (`BERVO:8001015`).
The `9xxxxxx` block holds groupings of variables, such as `Soil variable`, plus
`Constant`. Settled in PR #168.

The ontology has two roots, `BERVO:0000000` ("Variable") and `BERVO:8000232` ("Concept").
Neither has a `Category`. A term's ID block does not decide which root it descends from:
the ~212 constants under `Constant` (`BERVO:9000020`) carry `0xxxxxx` IDs and sit under
Concept, and `Quality control flag` (`BERVO:8000563`) sits under Variable. Pick the block
by the ID allocation table above and the parent by what the term is.

Nine properties predate this scheme and keep mnemonic local names: `BERVO:has_unit`,
`BERVO:Qualifier`, `BERVO:Attribute`, `BERVO:measured_in`, `BERVO:measurement_of`,
`BERVO:Context`, `BERVO:has_value_type`, `BERVO:involves_taxa`, `BERVO:involves_chemicals`.
Do not invent new mnemonic IDs; if a new property is genuinely needed, raise it in an issue
first, then add it to `MNEMONIC_IDS` in `src/scripts/validate_bervo_src.py`. A published
relation reused under its own ID goes in `EXTERNAL_PROPERTY_IDS` instead; `part of`
(`BFO:0000050`, from RO) and its inverse `has part` (`BFO:0000051`, from RO) are the two
reused properties, and BERVO imports neither RO nor BFO.

**To allocate a new ID**, take the next unused, non-retired number in the appropriate block:

```bash
just next-id 0          # next free variable ID (max + 1 across CSV and retired list)
just next-id 8          # next free concept ID
just next-id 9          # next free grouping class ID
just next-id 8 --fill   # opt-in: lowest unused, non-retired ID (deliberate gap reclamation only)
```

Use the default (`max + 1`) for all routine term additions; `--fill` is reserved for
deliberate gap reclamation when a curator wants to backfill unused interior IDs.

Never reuse an ID, even for a term that was removed. Obsolete terms stay in the template
with an `obsolete ` label prefix, `obsolete` set to `true`, no `Category` or `Parents`,
and a `replaced_by` where one applies. When a newly proposed row is dropped from
`bervo-src.csv` during PR review before merge, record its ID in
`src/ontology/bervo-retired-ids.tsv` (keeping the file sorted by ID) so `just next-id`
skips it and `just validate` rejects reuse.

The declared ranges live in `src/ontology/bervo-idranges.owl` (checked by `just validate`
and by ODK's `validate_idranges`).

## Adding or editing a term

1. Search first — `just find "<text>"` greps IDs, labels, definitions, synonyms, and the
   EcoSIM variable name and source file. Duplicate labels
   are a hard error, and near-duplicates are the most common review finding.
2. Allocate an ID with `just next-id <block>`.
3. Append the row to `src/ontology/bervo-src.csv`, matching the header width exactly.
4. Give it a `Category` that resolves to an existing label or ID.
5. Write a definition. House style: a noun phrase, no leading article, no restating the
   label, and it should read as an ontology definition rather than a dictionary gloss —
   *"The balance between incoming solar shortwave radiation and atmospheric longwave
   radiation…"*, not *"Net radiation is when…"*. Record where it came from in
   `Definition Source`.
6. Run `just validate`. Fix every error; read the warnings and decide.
7. Run `just build` to confirm ROBOT accepts the template.
8. Do **not** commit regenerated release artefacts (`bervo.owl`, `bervo-full.*`, `site/`)
   alongside a term change unless you are cutting a release. They create enormous diffs
   that hide the actual edit.

## Validation

`src/scripts/validate_bervo_src.py` checks what ROBOT does not. ROBOT will happily build a
subtly broken ontology from a broken template, so run the validator first.

**Errors** (fail CI): ragged rows, duplicate IDs, duplicate labels (case-insensitive
and normalised for whitespace, punctuation, and diacritics), malformed IDs, missing labels, unrecognised `Type`, references to terms that do not exist,
`Category`/`Parents` values that resolve to neither an ID nor a label, `DbXrefs` values
that are not CURIE-shaped, `NA` (or `N/A`, `none`, in any capitalisation) in a term-reference column,
`involves_chemicals`, `part_ofs`, `has_parts`, `Category`, `Parents` or `DbXrefs`, an `obsolete ` label prefix that disagrees with the `obsolete`
flag, a live term whose `Category`, `Parents`, `involves_chemicals`, `part_ofs` or `has_parts` names an
obsolete term, a restriction filler that names its own term, and a cycle in `part_ofs` or `has_parts`.

**Warnings** (do not fail CI): missing `Type`, IDs outside the allocated blocks, orphan
classes with no parent, mixed `Class`/`owl:Class` spelling, near-duplicate live labels
differing by a single non-digit insertion/deletion or adjacent transposition (on labels of
9+ normalised characters with equal token counts, pinned in `tests/test_validate_bervo_src.py`), unresolvable relationship
labels, annotation cells that reference an obsolete term, relationship cells that name
the term's own ID or label (summarised once per column when multiple rows match; run
`python3 src/scripts/validate_bervo_src.py --verbose` for per-row detail), a `replaced_by` that points at
another obsolete term, obsolete rows that still carry a parent, relationships or an
`involves_chemicals`, `part_ofs` or `has_parts` filler, an `involves_chemicals` filler with no subclasses (the
restriction then generalises nothing; reported once per filler), a `part_ofs` or `has_parts` filler that
is also the term's ancestor or descendant in `Category`/`Parents`, and `DbXrefs` prefixes
ROBOT cannot expand (reported once per prefix, not per row).

On cross-references specifically, see the "Cross-references to other ontologies" section of
the `bervo-terms` skill: map variables as well as concepts wherever a true equivalent
exists, verify the target term exists, and declare any new prefix in
`src/ontology/bervo.Makefile` or it is emitted as an unexpanded CURIE, which nothing
resolves.

The checked-in template is expected to be error-free at all times;
`tests/test_validate_bervo_src.py` enforces that. Behind the validator,
`tests/test_makefile_integration.py` builds the component, checks that the committed
`src/ontology/components/bervo-src.owl` is byte-identical to a fresh build, and fails if
any IRI in the component is relative or is anything but an `http:` or `https:` IRI, such
as an unexpanded CURIE. It runs the same IRI check on a freshly built `bervo.owl` and
`bervo-full.owl`, where a relative IRI has already been resolved against the component's
base and appears as `http://www.w3.org/2002/07/<value>`. It catches a bare `NA`, a value in
the wrong column and an undeclared prefix (issues #44, #41, #43), including cases the
validator only warns about, such as an undeclared `DbXrefs` prefix, and ones it does not
check for at all. It cannot tell whether an `http(s)` IRI names the right term. Tests
that invoke `robot` skip when `robot` is not on `PATH`.

## Working with the ontology from the command line

```bash
runoak -i src/ontology/bervo-edit.owl info BERVO:0000001      # term details
runoak -i src/ontology/bervo-edit.owl tree BERVO:0000000      # hierarchy
robot query -i bervo.owl -q src/sparql/terms.sparql out.tsv   # SPARQL over a release
```

The `src/sparql/` directory holds both reporting queries and `*-violation.sparql` QC
queries that ODK runs during `make test`.

## Pitfalls

1. **Never edit generated files.** If a change seems to belong in `components/bervo-src.owl`
   or a release artefact, it belongs in `bervo-src.csv` or `bervo-edit.owl` instead.
2. **Never re-encode the CSV.** Preserve CRLF endings and existing quoting. Append rows and
   edit cells in place; do not round-trip the whole file through a CSV writer that
   normalises quoting.
3. **`Category` is by label, not ID.** A typo in a category silently creates an
   unresolvable parent. The validator catches it; ROBOT does not.
4. **Labels must be unique.** Case-insensitively, and after normalising whitespace,
   punctuation, and diacritics. The ontology has had duplicate-label bugs before.
5. **Keep `bervo-idranges.owl` in sync with the ID block table.** `bervo-idranges.owl` is
   the source of truth for declared numeric ranges: `just validate` checks `bervo-src.csv`
   IDs and `idprefix` against it, and `just test` checks the file against the documented
   block table.
6. **Don't add release artefacts to a content PR.** `bervo-full.owl` alone is 3.5 MB.
7. **Docker is required for full ODK QC.** `just validate` and `just test` run without it;
   `just qc` does not.

## Repository layout

```
src/ontology/bervo-src.csv          # SOURCE OF TRUTH for all terms
src/ontology/bervo-retired-ids.tsv  # retired IDs never to be reused
src/ontology/bervo-edit.owl         # ODK edit file
src/ontology/bervo-odk.yaml     # ODK configuration
src/ontology/Makefile           # ODK-generated; do not hand-edit
src/ontology/bervo.Makefile     # BERVO-specific make targets; hand-edited
src/ontology/components/        # generated components
src/scripts/                    # helper scripts (validator, browser data, CSV tools)
src/sparql/                     # reporting and QC queries
tests/                          # pytest suite
docs/                           # mkdocs sources; docs/assets/data is generated
.claude/skills/                 # task-specific agent skills
.claude/rules/                  # path-scoped agent rules
```

## Agent skills

Task-specific instructions live in `.claude/skills/`:

- **bervo-terms** — adding, editing, and reviewing terms in `bervo-src.csv`, including
  EcoSIM provenance and cross-references to other ontologies
- **bervo-build** — building, validating, and releasing
- **bervo-pr-review** — reviewing a pull request that touches ontology content

Path-scoped rules in `.claude/rules/` apply automatically when you touch the files they
name.

## Conventions for agent-authored changes

- One logical change per branch and per pull request.
- Reference the issue number in the branch name (`issue123`) and the PR body.
- Say plainly in the PR what was generated versus hand-written.
- If you regenerate an artefact, say which command produced it so a reviewer can reproduce it.
- When a task is blocked on a curation judgement call (which parent, which definition
  source), surface the question rather than guessing — a wrong parent is harder to find
  later than a missing term.
