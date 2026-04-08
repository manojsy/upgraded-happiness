# Copilot Instructions — Study Guide Generator

## Project Context

This workspace generates LaTeX study guides from PDF lecture slides. It also generates Anki flashcard decks (CSV) — see `.github/anki-deck-instructions.md` for Anki-specific rules. The PDF files live in `C:\Chem\`. A Python virtual environment at `C:\Chem\.venv` has `pymupdf` installed for PDF text extraction.

**Course and semester are not hardcoded.** Infer them from the PDF filename (e.g., `Chapter 5 Lecture SP26.pdf` → course from context, semester = Spring 2026). If ambiguous, ask the user.

## Workflow

When the user asks to create a study guide from a PDF:

1. **Find the PDF** in the workspace using `file_search`.
2. **Extract text** from the specified page range using PyMuPDF (`fitz`). Use the Python executable at `C:/Chem/.venv/Scripts/python.exe`. Pages are 0-indexed internally but the user references them 1-indexed.
3. **Respect page boundaries strictly.** Only use content from the requested pages. If the user's listed topic headings begin on pages before the stated range, extract those earlier pages too — but confirm from the topic list, not by guessing.
4. **Generate a single self-contained `.tex` file** ready to compile in Overleaf. Save it in `C:\Chem\` with a descriptive filename (e.g., `ch5_stereochem_guide.tex`).

## LaTeX Document Style

Every generated guide must use this exact preamble structure and styling:

```latex
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{enumitem}
\usepackage{booktabs}
\usepackage{array}
\usepackage[dvipsnames]{xcolor}
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage{tcolorbox}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, decorations.pathmorphing, calc}

\tcbuselibrary{breakable}
```

### Header/Footer

```latex
\pagestyle{fancy}
\fancyhead[L]{<Course> -- <Topic>}
\fancyhead[R]{<Semester>}
\fancyfoot[C]{\thepage}
```

Replace `<Course>`, `<Topic>`, and `<Semester>` with values inferred from the PDF or provided by the user.

### Section Formatting

```latex
\titleformat{\section}{\large\bfseries\color{MidnightBlue}}{\thesection}{1em}{}
\titleformat{\subsection}{\normalsize\bfseries\color{RoyalBlue}}{\thesubsection}{1em}{}
```

### Colored Boxes (always include all four)

```latex
\newtcolorbox{keybox}[1][]{colback=blue!5!white, colframe=MidnightBlue, title=#1, breakable}
\newtcolorbox{warnbox}[1][]{colback=red!5!white, colframe=RedOrange, title=#1, breakable}
\newtcolorbox{tipbox}[1][]{colback=green!5!white, colframe=OliveGreen, title=#1, breakable}
\newtcolorbox{humorbox}[1][]{colback=violet!5!white, colframe=Plum, title=#1, breakable}
```

### Box Usage

| Box | Purpose |
|-----|---------|
| `keybox` | Core definitions, testable facts, important tables |
| `warnbox` | Common mistakes, exam pitfalls, "HIGH-YIELD" facts |
| `tipbox` | Intuition builders, analogies, "how to think about it" |
| `humorbox` | Wry, memorable humor that makes concepts stick |

## Content Requirements

### Tone & Pedagogy
- **Build conceptual intuition**, not rote memorization.
- Use **wry humor** (via `humorbox`) to make concepts memorable and distinct. Think dry wit, absurd analogies, and self-aware snark — never corny.
- Use **illustrative examples** from the slides, but do not introduce external topics.
- Every concept must include a **cross-reference** to the source: `(p.\,XX)` or `(pp.\,XX--YY)`.
- Write for **deep understanding, long-term retention, and exam recall**.
 - **2-minute derivation**: steps only, no prose
 - **Common trap**: “People mess this up when…”
 - **Spot-the-difference**: contrast two slide items (must cite both)

### Structure (in this order)

1. **Title block** with course name, chapter/page range, semester, and a note that all content comes from the lecture slides.
2. **Concept sections** — one `\section` per major topic heading from the PDF, with `\subsection`s as needed. Each section should include:
   - Clear explanation of the concept
   - At least one `tipbox` with intuition/analogy
   - `keybox` for core definitions or formulas
   - `warnbox` for common mistakes (where applicable)
   - `humorbox` for a memorable humorous take
   - TikZ diagrams where spatial/visual reasoning helps
3. **Conceptual Quiz Questions** (`\section`) — 10-15 questions that test *understanding*, not recall. Include multi-part questions, "what's wrong with this reasoning" prompts, and application problems. Every major section should have questions that require reasoning across multiple concepts. Include page references for where the relevant content can be found in the slides.
4. **Answer Key** (`\section`) — concise but insight-driven explanations for every question, with page references.

### TikZ Diagrams

- Use TikZ for:  diagrams, cycles and pathways, comparison tables/charts, process flows, structural schematics, concept maps, flowcharts, timelines, and any visual that aids spatial or relational reasoning.
- Keep diagrams clean and labeled. Use color meaningfully (not decoratively).
- Always `\usetikzlibrary{arrows.meta, decorations.pathmorphing, calc}`.

### What NOT to Do

- Do not use content from outside the specified page range.
- Do not expand beyond the conceptual scope of the listed topics.
- Do not generate separate summary markdown files.
- Do not use trivial recall questions ("What is the definition of X?"). Questions should require reasoning.
- Do not skip the humor. It's pedagogically load-bearing.

## File Naming Convention

Use lowercase, underscore-separated, descriptive names derived from the chapter/topic:
- `ch5_stereochem_guide.tex`
- `unit2_thermodynamics_guide.tex`
- `lec7_cell_division_guide.tex`
- `ch12_membrane_transport_guide.tex`

## Quick Reference: Full Generation Prompt Template

When the user gives a PDF name and page range, treat it as this implicit request:

> Extract pages [X]–[Y] from [PDF name]. Infer the course name and semester from the filename or ask if unclear. Identify all topic headings. Generate a complete LaTeX study guide following the project rules: intuition-first explanations with humor, cross-references to every page, TikZ diagrams, 10 conceptual quiz questions, and an answer key. Save as a `.tex` file in `C:\Chem\`.
