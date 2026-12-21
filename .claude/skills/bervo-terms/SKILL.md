---
name: bervo-terms
description: Add, edit, or review terms in the BERVO term template (src/ontology/bervo-src.csv). Use whenever a task involves creating a new BERVO term, changing a label, definition, parent, or relationship, resolving a term request issue, or checking whether a concept already exists in the ontology.
---

# Curating BERVO terms

All BERVO term content lives in one ROBOT template: `src/ontology/bervo-src.csv`.
Everything else is generated. See `references/column-contract.md` for the full
column-by-column reference.

## Always search first

```bash
just find "canopy temperature"
just show BERVO:0000123
```

Most term requests are already covered by an existing term or a synonym. If you find
a near match, propose adding a synonym to the existing term rather than a new term —
duplicate and near-duplicate terms are the hardest problem to unwind later.

## Adding a term

1. **Search** (above). Confirm it does not exist.
2. **Pick the block and allocate an ID:**

   | Block | Use for | Command |
   | --- | --- | --- |
   | `0xxxxxx` | Variables — measurable/computable model quantities | `just next-id 0` |
   | `8xxxxxx` | Concepts — units, qualifiers, attributes, contexts, materials | `just next-id 8` |
   | `9xxxxxx` | Grouping classes — organisational parents | `just next-id 9` |

   `just next-id` returns `max + 1` across both `bervo-src.csv` and
   `src/ontology/bervo-retired-ids.tsv`; use the default for all routine term additions.
   Pass `--fill` (e.g. `just next-id 8 --fill`) only for deliberate gap reclamation when
   a curator wants to backfill unused interior IDs. When a newly proposed row is dropped
   during review, record its ID in `src/ontology/bervo-retired-ids.tsv`, keeping the
   file sorted by ID.

   If you are unsure whether something is a variable or a concept: a *variable* is
   something a model reports or consumes as a number over time; a *concept* is
   something used to describe or qualify a variable.

3. **Choose a parent.** `Category` takes the parent's **label**. Find candidates with
   `just find`, and prefer an existing grouping class over inventing a new one.
4. **Append the row**, matching the header width exactly and preserving CRLF endings.
   Append in place — do not rewrite the file.
5. **Write a definition.** House style:
   - A noun phrase describing what the term *is*, not a sentence starting with the label.
   - No leading article; do not restate the label as a definition.
   - Say what it measures and, where it matters, over what and in what context.
   - Good: *"The balance between incoming solar shortwave radiation and atmospheric
     longwave radiation versus reflected shortwave and outgoing longwave radiation
     from terrestrial surfaces and vegetation."*
   - Bad: *"Net radiation is when radiation is net."*
   - Record provenance in `Definition Source`, e.g. `Definition source - Manual (JHC, Sep 25 2025)`.
6. **Fill the relationship columns** where they apply — `has_units` (a UCUM
   string such as `g.h-1/{grid}`, or `1` for a dimensionless number; see the
   `has_units` section of AGENTS.md), `attributes`, `measured_ins`, `measurement_ofs`, `qualifiers`,
   `contexts`, `value_types`. Each of those except `has_units` must name an existing
   term. Leave a cell empty when no value applies; `NA` is an error in all of them
   except `has_units`, where it means "no unit applies" (issue #127).
7. **Validate and build:**

   ```bash
   just validate
   just build
   ```

## Editing an existing term

- Changing a **label** changes the ontology's public surface and breaks any
  `Category`/relationship cell that referenced the old label. After a label change,
  run `just validate` and fix the references it flags.
- Never change an **ID**. If a term is wrong, obsolete it rather than repurposing it.
- To obsolete: prefix the label with `obsolete `, set `obsolete` to `true`, clear
  `Category` and `Parents` so the term leaves the hierarchy, empty the row's own
  relationship cells (`qualifiers`, `attributes`, `measured_ins`, `measurement_ofs`,
  `contexts`, `value_types`, `involves_chemicals`, `part_ofs`, `has_parts`), and put the successor's ID in
  `replaced_by` where one exists. Move any `DbXrefs` and useful synonyms to the successor, and re-point every
  relationship cell on other rows that named the old label. Keep the row and its
  definition; never delete it and never reuse the ID.
- The validator enforces this: the label prefix and the `obsolete` flag must agree
  (error); a live term whose `Category`, `Parents`, `involves_chemicals`, `part_ofs` or `has_parts` names an
  obsolete term is an error, because those five columns emit logical axioms; a reference
  to an obsolete term from any annotation column (`qualifiers`, `attributes`,
  `measured_ins`, `measurement_ofs`, `contexts`, `value_types`), a `replaced_by` that
  points at another obsolete term, or an obsolete row that still carries relationships or
  an `involves_chemicals`, `part_ofs` or `has_parts` filler, is a warning.

## Interpreting validator output

Errors always block. Warnings need a judgement call:

| Warning | What to do |
| --- | --- |
| `references '<label>' … did you mean '<other>'?` | Almost always a case or spelling typo. Fix it. |
| `references '<label>', which is not a term label` (no suggestion) | Either the target term needs creating, or the cell should be a literal. Ask a curator if unclear. |
| `has no Type` | Set `Class` unless it is a property. |
| `has no Category and no Parents` | Give it a parent unless it is one of the two roots (`Variable`, `Concept`) or a property. |
| `ID … outside the allocated blocks` | You allocated by hand. Use `just next-id`. |
| `<id>.<column> names the term itself` / `N row(s) name themselves in <column>` | Clear self-references you introduced; for pre-existing concept rows in `attributes`, `contexts`, `qualifiers`, or `measured_ins`, check with a curator first. |
| `near-duplicate label: '<A>' (row N) and '<B>' (row M) differ by one edit` | Check whether the two labels really name different quantities. Fix a genuine typo; if the pair is intentional (such as an IUPAC C1/C2 `meth-`/`eth-` pair), leave the labels alone and update the pin in `tests/test_validate_bervo_src.py`. |

There is a known backlog of 72 self-referential concept cells across `attributes` (36),
`contexts` (19), `qualifiers` (15), and `measured_ins` (2) left after issue #176 cleared
`measurement_ofs` (summarised as one warning per column; run
`python3 src/scripts/validate_bervo_src.py --verbose` to list all). Do not bulk-fix them
as a side effect of an unrelated task — they need curator judgement about whether each
concept was meant to mark itself as usable in that role. Fix only the ones your change
touches.

Similarly, five pre-existing `near-duplicate label` warnings are pinned in
`tests/test_validate_bervo_src.py` (`test_repository_near_duplicate_labels_are_pinned`) so
newly introduced typos fail CI: row 399 (`BERVO:0000404` / `BERVO:0000407`, a genuine
`take`/`taken` label problem that needs its own issue) and four intentional IUPAC
`meth-`/`eth-` chemistry pairs (`Methylnaphthalene`/`Ethylnaphthalene`,
`Chloromethane`/`Chloroethane`, `Dichloromethane`/`Dichloroethane`, and
`Methane delta carbon-13`/`Ethane delta carbon-13`). Do not "fix" the four chemistry
pairs.

## EcoSIM provenance

BERVO began as a catalogue of EcoSIM model parameters, and that origin is still the single
biggest thing about the term set: **1,757 of 5,879 terms (30%) carry an
`EcoSIM Variable Name` and a `File Name`** naming the EcoSIM source file they came from.

These two columns are provenance, not logical content — `EcoSIM Variable Name` emits
`oio:hasRelatedSynonym` and `File Name` emits `rdfs:comment`, so neither produces an
axiom. Note that the synonym does put the EcoSIM code identifier into the released
ontology, where lexical matchers and search will find it. They are the most useful
handle you have when a term request comes from someone working with the model.

### Finding a term from the model side

`just find` searches the EcoSIM variable name as well as labels and definitions, so a
request phrased in model terms resolves directly:

```bash
just find "Eco_NetRad_col"       # by EcoSIM variable name
just find "CanopyDataType"       # everything from one EcoSIM source file
```

Always try this before creating a term for an EcoSIM parameter. A variable that exists in
the model very often already exists in BERVO under a human-readable label you would not
have guessed from the code identifier.

### The source file usually tells you the category

There are 36 distinct EcoSIM source files, most of them data type files (`.txt`) and three of
them Fortran sources (`.F90`). **All but two map to one dominant BERVO `Category`**. The
two exceptions are `EcoSimSumDataType.txt` and `SurfPhysData.F90`. The other two Fortran
sources, `HydroThermData.F90` and `SoluteChemDataType.F90`, map cleanly. This is the strongest placement heuristic
available.

Shares run from 60% to 100% across the 34 that map (see below for the two that do not). The
seven files below are simply the **largest by term count**; their shares are typical
rather than exceptional — the median across all 36 files is 90%, and the mean of
these seven is 89%. A file's absence from this table says nothing about how strong its prior
is: `MicrobialDataType.txt` (98%), `SOMDataType.txt` (97%) and `SoilPhysDataType.txt` (96%)
are all stronger than most of what is shown. The weaker end — `NitroPars.txt` and
`FlagDataType.txt` at 60%, `ChemTracerParsMod.txt` 62%, `AqueChemDatatype.txt` 66% —
needs a judgement call. Check your own file rather than reading across from these:

| `File Name` | Dominant `Category` | Share |
| --- | --- | --- |
| `SoluteParMod.txt` | Constants for specific chemical reactions | 100% |
| `SoilBGCDataType.txt` | Soil biogeochemistry variable | 98% |
| `SoilWaterDataType.txt` | Soil and water variable | 97% |
| `CanopyDataType.txt` | Canopy variable | 91% |
| `ClimForcDataType.txt` | Climate force variable | 81% |
| `PlantDataRateType.txt` | Plant rate variable | 81% |
| `PlantTraitDataType.txt` | Plant trait variable | 77% |

When adding a term from a known EcoSIM file, check what its file's neighbours use:

```bash
just find "SoilBGCDataType.txt"
```

**The main exception is `EcoSimSumDataType.txt`**: its 32 terms spread across 11 categories
with a top share of 19%, because it is a summary/aggregation file with no natural home. The
heuristic tells you nothing there. `SurfPhysData.F90` is the other: it has only two terms,
in two categories.

Treat this as a strong prior, not a rule — the minority cases are real, and the category
should still be the most specific correct parent.

### Naming conventions in EcoSIM variable names

Suffixes mark the dimension a variable is resolved over. These are observed conventions,
so confirm against the definition rather than assuming:

| Suffix | Count | Reading |
| --- | --- | --- |
| `_col` | 365 | Column-level, i.e. aggregated over the whole ecosystem column |
| `_vr` | 304 | Vertically resolved, i.e. per soil layer. Only ~19% say so explicitly — confirm |
| `_pft` | 266 | Per plant functional type |
| `_brch` | 70 | Per branch (64% of definitions mention a branch) |
| `_2D`, `_2DH` | 43 | Two-dimensional / horizontal |

Prefixes group tracers and chemistry: `trcg_`, `trcs_`, `trcn_`, `trcSalt_`, `TRChem_`,
`DOM_`, and `Eco_`/`ECO_` for ecosystem-level quantities.

A term whose EcoSIM name differs only by suffix from an existing term is usually a genuinely
distinct variable (a column aggregate and its vertically resolved counterpart are different
things) — but say so explicitly in the definition, or the two become impossible to tell
apart.

> `EcoSIM Other Names` is populated on **zero** rows. Leave it alone rather than inventing a
> use for it.

## Variables are method-agnostic (no observed/modelled split)

BERVO variables name the quantity itself, not how a value was obtained (issue #78): `Air
temperature` (`BERVO:0001370`) is the same variable whether it comes from a model
parameter, a thermometer, or an unattributed lab notebook.

- **Never mint a separate "observed", "field", or "modelled" duplicate** for a quantity
  that already exists — map field observations (e.g. CHESS `L_2200`) and model outputs
  (e.g. EcoSIM `tlai_day_pft`) to the same variable (`Canopy leaf area index`,
  `BERVO:0001879`).
- **Do not add `Observed` (`BERVO:8000483`) or a modelled qualifier to `qualifiers`** as
  a default on variables (no `Modelled`/`Modeled`/`Simulated` term exists in
  `bervo-src.csv`). Method and instrument provenance belong in the dataset's metadata
  (BERVO models methods as concepts under `Method`, `BERVO:8000303`, such as `X-ray
  diffraction` `BERVO:8000911` and `Grab sampling` `BERVO:8000970`, for datasets to
  reference). Method-restricted variables are rare (no current BERVO variable restricts
  the method); separately, `Gap-filled` (`BERVO:8001086`, under `Quantitative value`) is
  a qualifier concept available for `qualifiers`/dataset use (not yet referenced on any
  row in `bervo-src.csv`; e.g., for AmeriFlux `_F` series). `Measured wind speed`
  (`BERVO:0001372`, named to distinguish the variable from the `Wind speed` concept
  `BERVO:8000278`) and the four `Measurement of …` variables (`BERVO:0000683`, `BERVO:0000684`, `BERVO:0001066`, `BERVO:0001350`) are
  label disambiguations/legacy names rather than method-restricted terms or a pattern to
  copy.

## One organism or many

Organism-level variables are in scope, and a variable does not say whether it describes one
organism or cell or a population of them (issue #347). `Cell width` (`BERVO:0004404`) covers
both. Do not mint a separate version for a population mean or maximum; whoever uses the term
adds a qualifier such as `Mean` or `Maximum`. A different quantity, such as a total or an
amount per unit area, is still a separate term.

## Reference conditions go in `contexts`

A condition a value is measured or reported under goes in `contexts`. It does not go in
`qualifiers`, and it does not go in the label or in `has_units`. `Standard ambient
temperature` (`BERVO:8000249`) is the main case. It describes the conditions of the
measurement, not a property of the value.

| Row | `has_units` | `contexts` |
| --- | --- | --- |
| `Rate of leaf initiation` | `h-1` | `Standard ambient temperature` |
| `Rubisco carboxylase activity` | `umol.g-1.h-1` | `Standard ambient temperature` |

So write `Rate of leaf initiation`, not `Rate of leaf initiation at 25 oC`, and `umol.g-1.h-1`,
not `umol g-1 h-1 at 25 oC`. The definition can still say "at 25 degrees Celsius".

One exception is settled. The eight `… solubility coefficient at standard ambient
temperature` rows keep the phrase in their labels (issue #99).

Named reference states follow the same rule: the soil water states `Field capacity` and
`Wilting point` go in `contexts` (issue #83). `Dewpoint` is the exception. A dewpoint
temperature is the dewpoint itself, so `Dewpoint` goes in `attributes` (PR #110).

A root variable's axis order goes in `contexts` too: `Primary axes` (`BERVO:8000798`) or
`Secondary axes` (`BERVO:8000163`), alongside `Root` or `Root layer` in `measured_ins`
(issue #161). This holds even when the axes are what is counted, as on `Root primary axis
number`. Where `measurement_ofs` is filled, it keeps the material: `Root` on `Root layer
element primary axes`, `Organic carbon` on `Root carbon primary axes`. A secondary row
carries the same `measured_ins` and `measurement_ofs` as its primary counterpart.

## Variables that involve a set of chemicals

Some variables apply to *any* chemical rather than a named one — `Gaseous diffusivity`
alongside the specific `Gaseous argon diffusivity`. For those, `involves_chemicals` carries
the fact that a set is involved, and `measurement_ofs` names the medium or class rather than
a substance:

| Term | `measurement_ofs` | `involves_chemicals` |
| --- | --- | --- |
| `Gaseous argon diffusivity` | `Argon` | *(blank)* |
| `Gaseous diffusivity` | `Gas` | `Chemical` |

`involves_chemicals` is a **`C … some % SPLIT=|`** column, as `part_ofs` and `has_parts` are: it emits an OWL
existential restriction rather than an annotation, so its value must name a class. `Chemical`
(`BERVO:8000586`) is the general filler. Do not put a literal or a bare adjective there —
`just validate` reports an unresolvable filler as a hard error.

**`NA` is an error here**, as in the term-reference columns beside it; in a restriction it
would end up inside a subclass axiom. Leave the cell empty when the variable does not range
over chemicals.

**The variable ranging over many chemicals is what earns the column; the filler is still one
class.** All 54 uses today are the single generic `Chemical` — do not enumerate the
individual substances there. The column is `SPLIT=|` and each filler is checked
independently, so several are possible, but nothing uses that yet and a specific substance
belongs in `measurement_ofs`.

Leave it blank unless the variable genuinely ranges over multiple chemicals. A variable about
one named substance should say so in `measurement_ofs` instead.

The restriction only means something because `Chemical` has subclasses: the named
substances sit under it, directly or via `Element`, `Ion`, `Organic compound`, `Mineral`, or
`Chemical pool` (issue #56). A new substance goes under `Chemical` or one of those, not
directly under `Concept`. The validator warns when a filler has no subclasses at all, and
`src/sparql/variables-involving-chemicals.sparql` lists every variable that reaches
`Chemical` by either route.

## Parts and wholes

`Category` and `Parents` say a term is a **kind of** another. `part_ofs` says it is a **part
of** another: a matric potential is one part of a total water potential, not a kind of one
(issue #201). The column emits `C BFO:0000050 some % SPLIT=|`, an existential restriction on RO's
`part of`, and takes the whole's label or ID. It is not a parent, so the term still needs a
`Category`.

**Fill it on the part's row, never the whole's.** `Flower SubClassOf 'part of' some Plant`
says every flower is on some plant. It does not say every plant has a flower, so a part may
be absent from a given whole. That is the reason for the direction: the reverse axiom, `has
part` on the whole, would require every plant to bear flowers.

Use it only when every instance of the part belongs to some instance of the whole. An
instance here is a quantity of a particular system, not a measurement event: the osmotic
potential of a soil is a term of that soil's total whether or not anyone measured the total.
The members of a panel fail the test, so `part_ofs` is wrong for them: a panel is a grouping
for reporting, and the quantity exists whether or not any panel was run. A panel with fixed
contents — or a chemical compound with fixed elemental/ionic constituents — uses the inverse
column `has_parts` (`C BFO:0000051 some % SPLIT=|`, RO's `has part`) on the whole's row
instead (issue #60). A member that is only sometimes in a panel fits neither axiom.

The part must also fall within the scope of the whole, so a micropore total takes
micropore-scoped parts, not soil-scoped ones.

A dispersal unit fails the test, because its normal life includes time away from the parent:
a seed in the soil is on no plant. `Seed`, `Pollen`, `Fruit` and `Diaspore` have no
`part_ofs`, and neither do `Cotyledon` and `Husk`, which travel with one. A part that merely
senesces, falls or is cut keeps its whole, so `Flower`, `Cone`, `Leaf` and `Wood` name
`Plant`. So does `Ovule`, which becomes the seed while still attached.

Several fillers mean all of them, not either. `Stoma` occurs on leaves and on stems, so it
names what those share, `Plant`, not `Leaf|Stem`. A subclass inherits the axiom, so `Fine
root` needs none of its own. That is also why `Plant part`, `Reproductive structure` and
`Plant organ` stay empty: a filler on any of them would reach the dispersal units beneath it.

Plant anatomy sits under `Plant part` (`BERVO:8001352`), directly or through `Plant organ`,
`Plant tissue` or `Reproductive structure`. Never parent a part on `Plant`, which is the
organism (issue #215). A plant process goes under `Plant growth process` where it is growth
or development, otherwise `Biological process`, and a collection of parts, such as
`Aboveground plant material`, under `Plant material`.

| Row | `part_ofs` |
| --- | --- |
| `Soil micropore matric water potential` | `Elevation adjusted total soil micropore total water potential\|Soil water potential` |
| `Osmotic soil water potential` | `Soil water potential` |
| `Soil micropore osmotic water potential` | `Elevation adjusted total soil micropore total water potential` |
| `Root turgor water potential` | `Root total water potential` |

`part of` and `has part` are transitive inverses (declared in `bervo-edit.owl`), so name the
nearest whole in `part_ofs` and the nearest chemical constituents in `has_parts` (sorted
alphabetically): ionic compounds and salts take the ion where BERVO has it (e.g. `Iron
phosphate` has `Iron|Phosphate`, and `Phosphate` has `Oxygen|Phosphorus`, entailing `Iron
phosphate has part some Phosphorus`), while molecular compounds such as oxyacids take elements
(e.g. `Phosphoric acid` has `Hydrogen|Oxygen|Phosphorus`). Class inheritance applies too
(`Organic compound` has `Carbon`, inherited by all organic subclasses). Note that ELK (OWL 2
EL, the release reasoner) reasons over transitivity and class inheritance cleanly but ignores
`InverseObjectProperties`, so queries traversing a `has_parts` assertion in the `part of`
direction are not entailed in the reasoned release. BERVO imports neither RO nor BFO: each
property has its own row in the template because ROBOT cannot parse the column without one,
and RO's continuant and occurrent axioms do not apply. A term is usually a kind of a thing or
a part of it, not both, so the validator warns when a `part_ofs` or `has_parts` filler is also
the term's ancestor or descendant in `Category` or `Parents`. `NA` is an error here, a filler
must not be obsolete, a term cannot be part of itself, a row cannot name the same filler in
both `part_ofs` and `has_parts`, and neither column nor their combined mereological graph can
form a cycle. `src/sparql/part-of-pairs.sparql` and `src/sparql/has-part-pairs.sparql` list
the asserted pairs.

## Cross-references to other ontologies

The `DbXrefs` column maps a BERVO term to an equivalent term elsewhere. There are 2,632
cross-references on 2,353 terms today — about 40% of the ontology (run `just stats` for
live counts).

### Map variables as well as concepts

**Map any term that has a true equivalent, variable or concept.** When you add a variable,
look for an equivalent in the vocabularies BERVO aligns with as part of adding it, not as a
later pass.

Today 1,499 of the 2,353 cross-referenced terms are variables (`0xxxxxx`, largely via NVS
P07 CF standard names and ODM2 variable names) and 854 are concepts (`8xxxxxx`, largely
via COMO, ODM2, CHEBI, and ENVO). Vocabularies of observables — such as NVS P07
(`NVS.P07:<id>`) and ODM2 variable names (`docs/odm2-variablename.md`,
`ODM2:variablename/<term>`) — map directly onto variables, while domain ontologies such as
CHEBI, ENVO, PO, PATO, and COMO map primarily onto concepts.

The care a variable needs is in checking that the two are the same quantity: the same
thing measured, the same property, the same context. A BERVO variable is often narrower
than a generic observable. EcoSIM variables are per soil layer, per plant functional type,
or hourly, and a model-specific composite such as *Cumulative ecosystem heterotrophic
respiration* may have no equivalent at all. A broader external term is not an exact
equivalent.

Most terms carry exactly one cross-reference; 258 carry two (typically a domain ontology
plus an ODM2 concept) and 10 carry three or more. Leave the column blank when no good match exists — a wrong mapping is
worse than none.

### Which ontology to reach for

Run `just stats` for live per-prefix cross-reference counts.

| Prefix | Use for |
| --- | --- |
| `NVS.P07` | NERC Vocabulary Server P07 CF standard names — observable variables |
| `ODM2` | ODM2 controlled vocabularies, as `ODM2:<scheme>/<id>` — *Nitrite* → `ODM2:speciation/NO2`, *Rock* → `ODM2:medium/rock`, *Stream* → `ODM2:sitetype/stream`, *Albedo* → `ODM2:variablename/albedo` |
| `COMO` | Measurement and experiment metadata concepts |
| `CHEBI` | Chemical entities — *Nitrous oxide* → `CHEBI:17045` |
| `ENVO` | Environmental materials, features, landforms, biomes, soil water states, soil types and texture classes — *Runoff* → `ENVO:06105211`, *Stream* → `ENVO:00000023`, *Field capacity* → `ENVO:06105302` |
| `PO` | Plant anatomy and development — *Leaf* → `PO:0025034` |
| `TO` | Plant Trait Ontology — plant morphological and physiological traits |
| `CHMO` | Chemical and analytical methods — *Raman spectroscopy* → `CHMO:0000656` |
| `PATO` | Qualities and properties — *Concentration* → `PATO:0000033` |
| `MIXS` | Sequence-metadata standard fields |
| `GO` | Biological processes — *Biological process* → `GO:0008150` |
| `ENVTHES` | EnvThes, the LTER-Europe environmental thesaurus — *Crown fire* → `ENVTHES:20380` |
| `NCBITaxon` | Taxa — *Fungi* → `NCBITaxon:4751` |
| `NCIT` | NCI Thesaurus — general scientific/measurement concepts |
| `OBA` | Ontology of Biological Attributes, traits of an organism or its parts — *Cell length* → `OBA:2040145` |
| `AGRO` | Agronomy — *Irrigation* → `AGRO:00000006` |
| `CL` | Cells and cell types — *Cell* → `CL:0000000` |
| `COB` | Core Ontology for Biology and Biomedicine — *Organism* → `COB:0000022` |
| `OBI` | Ontology for Biomedical Investigations — assay and data-transformation concepts |
| `STATO` | Statistical Methods Ontology — statistical descriptors |

`ODM2` covers the ODM2 speciation, medium, site type, and variable name vocabularies (see
`docs/odm2-speciation.md`, `docs/odm2-medium.md`, `docs/odm2-sitetype.md`, and
`docs/odm2-variablename.md`); the same
prefix serves its other vocabularies, with the scheme name in the local part. The site types
map onto the features a site sits on: natural ones under `Environmental feature`
(`BERVO:8000400`, with `Water body` and `Landform` beneath it) and built ones under
`Human construction` (`BERVO:8000726`, with `Facility` and `Sewer` beneath it).

`COMO` is the dominant prefix and covers the generic measurement/experiment vocabulary
(`BERVO:8000298`–`BERVO:8000527` are largely a systematic COMO mapping): *Experimental
context*, *Replicate series*, *Standard deviation*, *Genome N50*, and so on. Follow that
existing pattern when adding a term in that space.

### Verify the target term exists

Never assert a cross-reference you have not checked — a plausible-looking ID that does not
exist is worse than no mapping, because it looks authoritative.

```bash
runoak -i sqlite:obo:chebi info CHEBI:17045
runoak -i ols:envo info ENVO:06105211
```

### Prefixes must be declared to resolve

`DbXrefs` is declared `AI oio:hasDbXref SPLIT=|` — the value is emitted as an **IRI**, not a string.
ROBOT expands OBO-registered prefixes (`CHEBI`, `ENVO`, `PO`, `PATO`, `GO`, `AGRO`, …) to
absolute IRIs automatically. Anything else is emitted as an **unexpanded CURIE**. That is
technically an IRI whose scheme is the prefix (`notreal:`), and nothing resolves it, so it is
silently meaningless:

```xml
<!-- ENVO: correct, absolute -->
<oboInOwl:hasDbXref rdf:resource="http://purl.obolibrary.org/obo/ENVO_06105211"/>

<!-- An undeclared prefix: an unexpanded CURIE -->
<oboInOwl:hasDbXref rdf:resource="NOTREAL:0000129"/>
```

All 275 `COMO` values were emitted this way until issue #129 declared
`COMO: http://purl.obolibrary.org/obo/COMO_`.

`just validate` reports this as one grouped warning per undeclared prefix. **Do not add a
cross-reference using a new prefix without also declaring it** with `--add-prefix` in the
`robot template` call in `src/ontology/bervo.Makefile`, alongside the existing `BERVO:`,
`oio:`, `MIXS:`, `ODM2:` and `COMO:` declarations.

Map a new prefix to the vocabulary's own namespace, as `MIXS: https://w3id.org/mixs/` and
`ODM2: http://vocabulary.odm2.org/` do. Use `http://purl.obolibrary.org/obo/PREFIX_` only for
an ontology actually registered with the OBO Foundry; minting under that namespace for
anything else makes the resource look like an OBO ontology, and its IRIs will repoint if
someone else later registers the prefix there.

`COMO: http://purl.obolibrary.org/obo/COMO_` is the one exception (issue #129). COMO, CORAL's
Context and Measurement Ontology, is not an OBO Foundry ontology, but its source `.obo` declares
no `idspace`, so the standard OBO-to-OWL conversion mints exactly that IRI, and BioPortal
lists that root. The IRIs are absolute but do not dereference: the PURL server falls through
to its default redirect rather than a term page. Do not copy this pattern for a new prefix.

A `DbXrefs` value that is not CURIE-shaped at all (a bare word such as `Class`) is a hard
error — it usually means a value landed in the wrong column.

### The same trap applied to `NA`

`qualifiers`, `attributes`, `measured_ins`, `measurement_ofs`, `contexts`, and `value_types`
are all `AI` columns too. `NA` in them was emitted as a relative IRI, a different
malformation from an undeclared prefix but just as meaningless:

```xml
<bervo:BERVO_Qualifier rdf:resource="NA"/>
```

The template once held 9,453 of these (issue #44). They were removed in issue #127: most
were a bulk default (`src/ontology/measured_ins_changes_log.txt` records 1,507 `measured_ins`
cells moved from empty to `NA` in one pass), so they did not record a curator's decision.
The validator now rejects `NA` in these columns. Leave a cell empty when no value applies.

## What not to do

- Do not edit `src/ontology/components/bervo-src.owl` or any `bervo*.owl/obo/json`.
- Do not re-encode or reformat the CSV.
- Do not commit regenerated release artefacts with a term change.
- Do not add new mnemonic (non-numeric) IDs.
