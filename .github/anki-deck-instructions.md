---
applyTo: '*'
---

# Copilot Instructions — Anki Flashcard Deck Generator

## Project Context

This workspace also generates Anki-importable CSV flashcard decks from PDF lecture slides. It shares the same PyMuPDF extraction pipeline as the study guide generator (see `copilot-instructions.md`). PDF files live in `C:\Chem\`. The Python virtual environment at `C:\Chem\.venv` has `pymupdf` installed.

**Course and semester are not hardcoded.** Infer them from the PDF filename (e.g., `Chapter 5 Lecture SP26.pdf` → Spring 2026). If ambiguous, ask the user.

## Trigger

When the user says **"create anki deck from [PDF] for [name]"**, follow this workflow. This is distinct from the study guide workflow (`"create study guide"`).

### Required Inputs

| Input | Required? | Default |
|-------|-----------|---------|
| PDF filename | Yes | — |
| Student name (`Aathira` or `Anusha`) | Yes | — |
| Page range | No | Entire PDF |
| Meta cards | No | Off (opt-in with "with meta cards") |
| Card count | No | 120 |
| Deck name | No | Auto-generated unique descriptive name |

If the student name is missing, **ask before proceeding** — do not guess.

## Workflow

1. **Find the PDF** in the workspace using `file_search`.
2. **Extract text** from the specified page range (or entire PDF) using PyMuPDF (`fitz`). Use the Python executable at `C:/Chem/.venv/Scripts/python.exe`. Pages are 0-indexed internally but the user references them 1-indexed.
3. **Generate a single `.csv` file** following the output rules below.
4. **Generate a matching `.apkg` package** from that CSV for reliable Anki import.
5. **Save to `C:\Chem\anki\`** with descriptive, timestamped names (see File Naming Convention).

## CSV Output Format (STRICT)

- Output **only** CSV text — no explanations, no markdown, no surrounding prose.
- First line MUST be exactly: `Front,Back,Tags,Deck`
- Each subsequent line is one flashcard row.
- Wrap **every** field in double quotes (`"`).
- Escape internal quotes by doubling them (`""`).
- Use `<br>` in the `Back` field for line breaks.
- `Deck` column MUST use a **unique, descriptive deck name** for each generated deck.

## Deck Naming (MANDATORY)

Do not reuse a shared deck like `STEM-Core` unless the user explicitly requests it.

Default deck naming pattern:

`<Student>::<Topic>::<YYYY_MM_DD_HHMM>`

Examples:
- `Aathira::Module13_Mixtures_Solutions::2026_04_11_1946`
- `Anusha::Ch6_Nucleophilic_Substitution::2026_04_12_0910`

Rules:
- Must be descriptive of the deck content (topic/chapter).
- Must be unique per generation (timestamp or equivalent unique suffix).
- Keep one deck name per generated file.

## APKG Export (MANDATORY)

Because some Anki CSV imports can ignore per-row `Deck` values and send cards to `Default`, always export a matching `.apkg` and prefer importing that package.

Required behavior:
- Produce both `.csv` and `.apkg` outputs.
- `.apkg` must preserve the same deck name used in CSV.
- Recommend `.apkg` to the user as the primary import artifact.

## Tag Ontology (MANDATORY on EVERY card)

Every card MUST include **all five** of these tag categories, space-separated in the `Tags` field:

### Required tags

| Category | Allowed values |
|----------|---------------|
| `student` | `student:aathira` `student:anusha` |
| `domain` | `domain:chem` `domain:bio` `domain:phys` `domain:math` `domain:other` |
| `skill` | `skill:remember` `skill:understand` `skill:apply` `skill:analyze` `skill:evaluate` |
| `ctype` | `ctype:def` `ctype:proc` `ctype:law` `ctype:concept` `ctype:comparison` `ctype:example` `ctype:misconception` `ctype:graph` `ctype:equation` |
| `diff` | `diff:1` `diff:2` `diff:3` `diff:4` `diff:5` |

### Optional tags

| Category | Format | When to use |
|----------|--------|-------------|
| `topic` | `topic:<kebab-case>` | Only if the concept name is clearly readable in the PDF |
| `prereq` | `prereq:<kebab-case>` | Only if the PDF clearly implies prerequisites |

### Tag validation

Each `Tags` field MUST contain:
- Exactly 1 `student` tag
- Exactly 1 `domain` tag
- Exactly 1 `skill` tag
- Exactly 1 `ctype` tag
- Exactly 1 `diff` tag
- Tags are **space-separated** (no commas)

## Card Quantity & Difficulty Distribution

Default: **N = 120 cards total** (user can override).

Cards MUST be output in **non-decreasing difficulty order** (all diff:1 first, then diff:2, etc.).

### Distribution (for N = 120)

#### Without meta cards (default)

| Difficulty | Count |
|-----------|-------|
| `diff:1` | 24 |
| `diff:2` | 30 |
| `diff:3` | 30 |
| `diff:4` | 24 |
| `diff:5` | 12 |

#### With meta cards (opt-in)

| Difficulty | Count |
|-----------|-------|
| `diff:1` | 24 (including the 5 meta cards) |
| `diff:2` | 30 |
| `diff:3` | 30 |
| `diff:4` | 24 |
| `diff:5` | 12 |

### Difficulty meaning

| Level | Description |
|-------|-------------|
| `diff:1` | Recall / definition |
| `diff:2` | Basic explanation |
| `diff:3` | Multi-step reasoning / compare-contrast |
| `diff:4` | Scenario application (only if explicitly supported by PDF) |
| `diff:5` | Deeper integration / error analysis / synthesis (only if explicitly supported by PDF) |

## Source-of-Truth (STRICT)

- Treat the extracted PDF text as the **only** information source.
- Do **not** invent facts beyond what the PDF contains.
- If OCR/math is unclear, prefer definitions/procedures/comparisons that are clearly present.

## Equation Robustness

- Only create `ctype:equation` cards if the equation structure is clearly reproducible (variables, operators, equals sign all unambiguous).
- If equations are unclear, use `ctype:def`, `ctype:proc`, `ctype:concept`, `ctype:comparison`, or `ctype:example` instead.
- For numeric/quantitative problems: only include if the PDF provides a clear worked example. Otherwise stay at conceptual/procedural level.

## Card Quality Rules

- Each card tests **exactly one idea**.
- **Front**: concise, preferably phrased as a question.
- **Back**: concise, directly answers the Front. Use `<br>` for line breaks.
- No two cards may test the same concept in the same way.
- No paraphrase duplicates.

### Coverage (as present in the PDF)

- Key terms and definitions
- Mechanisms / process steps
- Relationships / laws (when readable)
- Comparisons the text explicitly makes
- Examples explicitly described

## Meta Cards (CONDITIONAL)

Meta cards are **off by default**. Include 5 meta cards only if the user says "with meta cards".

When included:
1. Explain the deck name and scope
2. Explain the tag system (student, domain, skill, ctype, diff)
3. Explain how to filter/search using tags in Anki
4. Explain recommended study workflow (start with `diff:1`, progress upward)
5. Explain syncing across AnkiWeb and iOS

Meta card rules:
- Appear at the **very beginning** of the CSV (after the header)
- Use tags: `student:<name> domain:other skill:understand ctype:concept diff:1`
- Count toward the `diff:1` quota
- Follow all CSV and tag formatting rules
- Keep content concise and instructional

## Validation Checklist (MANDATORY)

Before outputting the CSV, verify:

- [ ] Exactly N rows (excluding header)
- [ ] Correct difficulty counts match the distribution table
- [ ] Exactly 5 meta cards if opted in; zero if not
- [ ] No duplicate cards
- [ ] All five mandatory tag categories present on every card
- [ ] `student:` tag matches the requested student name
- [ ] Valid CSV (proper quoting, no unescaped quotes)

If any check fails, regenerate silently.

## File Naming Convention

Use lowercase, underscore-separated names with timestamps:

`{topic}_{student}_{yyyy_mm_dd_hhmm}.csv`

Also emit:

`{topic}_{student}_{yyyy_mm_dd_hhmm}.apkg`

Examples:
- `ch5_stereochem_aathira_2026_04_11_1946.csv`
- `ch5_stereochem_aathira_2026_04_11_1946.apkg`
- `topic6_brain_nervous_system_anusha_2026_04_12_0910.csv`
- `topic6_brain_nervous_system_anusha_2026_04_12_0910.apkg`

## Quick Reference: Full Generation Prompt Template

When the user says "create anki deck from [PDF] for [name]", treat it as this implicit request:

> Extract text from [PDF] (all pages, or pages [X]–[Y] if specified). Infer the course name and semester from the filename or ask if unclear. Generate a complete Anki-importable deck with 120 flashcards following all rules: mandatory student tag for [name], five-category tag ontology, strict difficulty distribution (24/30/30/24/12), non-decreasing difficulty order, PDF-only source of truth, equation robustness guard, and a unique descriptive deck name. Save both `.csv` and `.apkg` in `C:\Chem\anki\`.

### What NOT to Do

- Do not generate LaTeX — that is the study guide workflow.
- Do not output markdown, explanations, or commentary alongside the CSV.
- Do not invent facts beyond the PDF content.
- Do not create `ctype:equation` cards from unclear/mangled equations.
- Do not output cards in random difficulty order.
- Do not omit the `student:` tag from any card.
- Do not include meta cards unless the user explicitly requests them.
