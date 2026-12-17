---
name: verbose-study-guide
description: >-
  Use when creating a comprehensive, exam-grade textbook guide or course reference PDF
  from lecture slides, past exams, and technical project reports using direct
  everyday-to-technical multi-paragraph prose (no forced analogies or comics), a
  Main-Chapters-Only 2-pass Table of Contents, full-width photos/planar SVG circuits/labeled
  theoretical curves, verbatim EXAM QUESTION boxes above worked solutions, a Master Formula
  Sheet, optional A4 landscape pull-out matrices, and automatic < 5 MB preview compression.
  Prefer simple-study-guide instead when the user asks for short intuitive explainers with
  editorial comics and extended everyday analogies.
---

# Verbose Study Guide & Exam-Grade PDF Ruleset

Build exhaustive, crisp, exam-ready engineering and technical study guides directly aligned with the user's guiding questions, lecture slides, past exam papers, and group project reports.

---

## 1. Source Processing & Guiding-Question Alignment

1. **Ignore Handwritten Red Markup:** Disregard all handwritten or highlighted red annotations/scribbles across source lecture slides; extract strictly the typed core material, diagrams, tables, and equations.
2. **Exhaustive Coverage Across All Source Decks:** Synthesize all uploaded slides (both older and newer decks), assignment briefs, past exams, and project reports rather than cherry-picking highlights.
3. **Arrange Around the User's Guiding Questions:** Organize top-level sections so they answer the user's explicit prompts and exam questions directly, rather than forcing an unrelated textbook ordering when the user provided a numbered question list.
4. **Separate Dedicated References When Requested:** Keep ultra-dense 1–2 page cheat sheets (for example, signal conditioning topologies) separate from the multi-chapter long exam guide unless explicitly asked to merge them.

---

## 2. Writing Voice: Direct Everyday-to-Technical Prose

1. **Direct Everyday Explanation First (No Forced Analogies or Comics):** Open every new concept, sensor, or project topic with a clear paragraph in **everyday words explaining the mechanism just as it is**. Do **not** invent cutesy metaphors, forced storytelling detours, or editorial comics.
2. **Gradual Introduction of Technical Terminology:** Immediately after the everyday explanation, introduce proper engineering and scientific terminology, defining every new technical term clearly in plain language on first use.
3. **Connected Multi-Paragraph Full Sentences:** Write substantive explanations in full, well-connected grammatical paragraphs so a reader or grader unfamiliar with the background can read a section once and understand the complete mechanism and data flow. Never shrink complex explanations into terse 1–2 sentence fragments.
4. **Explicit Equation Anatomy & Data Flow:**
   - Format **all** equations, variables, and symbols using LaTeX (`$...$` inline, `$$...$$` display). Never leave plain-text approximations such as `F_c = ma` or `V = I*R`.
   - Clearly identify the **independent variable(s)** and **dependent variable(s)** for every governing equation and theoretical graph.
   - Immediately follow every equation box with an explanation in plain words describing what each variable means, what numerical or calibration values update the model parameters, and how live readings flow through the equation to produce the final calibrated output.
5. **Numbered Procedures & Engineering Trade-Offs:**
   - Present calibration and characterization procedures as clear numbered steps in approachable language while defining advanced terms (for example, hysteresis, OLS linear regression, common-mode rejection ratio, Jacobian noise floor).
   - Pair every device, sensor, or architecture with dedicated **Upsides, Downsides & Ideal Operating Conditions**.

---

## 3. Modular Exam-First Document Blueprint

1. **Page 1 — Simple Main-Chapters-Only Table of Contents:**
   - Open on Page 1 with a dark header banner (`Kicker`, `Document Title`, `Subtitle`), a clean **Main Chapters Only** Table of Contents (never list subchapters), exact **2-pass auto-discovered page numbers** (`{{TOC:<key>}}`), and an open-book exam quick-navigation box (`badge_box`).
2. **Core Methodologies & Guiding Questions Chapters:**
   - Answer core methodological questions thoroughly (for example, sensor calibration vs. sensor characterization, and system-level calibration vs. system-level characterization).
3. **2-Page-Per-Item Encyclopedia Spread Pattern (For Multi-Sensor / Multi-Device Catalogs):**
   - **Page A:** Item banner + **Everyday Explanation** + **Technical Working Principle** + **Full-Width Photo & Working Schematic Side-by-Side (100% column width)** + **Governing Equations Box** (display LaTeX + plain-words data flow).
   - **Page B:** **Full-Width Theoretical Response Curve** (with explicit independent/dependent axis labels) + **Numbered Calibration Process** + **Numbered Characterization Process** + **Upsides, Downsides & Best Operating Conditions**.
4. **Past Exam Worked Solutions (`EXAM QUESTION` Boxes):**
   - Place an unbreakable amber **`EXAM QUESTION`** `badge_box` containing the **exact verbatim exam question** directly above every worked solution. When an original exam prompt is non-English (for example, Indonesian), include both the verbatim original text and a faithful English translation inside the box.
   - Show all mathematical derivation and arithmetic steps cleanly without skipping intermediate steps, followed by complete written answers to every sub-part `(a)`, `(b)`, `(c)`, etc.
5. **Master Formula Sheet & Optional Pull-Out A4 Landscape Appendix:**
   - End the portrait chapters with a compact **Master Formula, Variable & Conditioning Sheet** organizing equations, variables, units, and typical signal conditioning chains.
   - When comparative system-design lookup tables require wide multi-column visibility (for example, a 5-column *Measurand → Direct Sensor → Indirect Q2 Pathway → Conditioning → Calibration* matrix), place them at the very back using `@page landscape_page` (`A4 landscape`) so they print as pull-out sheets without shrinking portrait text.

---

## 4. Visuals, Full-Width Media & Planar Vector Circuits

1. **Full Page Width Visual Rule:** Stretch all real hardware photographs, working principle schematics, and theoretical response curves to fill `100%` of the printable page width inside portrait pages (except when authoring a separate 1–2 page multi-column dense cheat sheet).
2. **Planar Zero-Crossing Vector SVGs (`scripts/svg_circuit_primitives.py`):**
   - Draw clean electrical circuits and signal-flow diagrams as integer-coordinate vector SVGs using IEEE/IEC symbols (`resistor_h/v/diag`, `cap_h/v`, `diode_h/v`, `opamp`, `vcc`, `gnd`, `dot`, `pin`, `wire`, `box`).
   - Route wires orthogonally with **zero unjoined wire crossings** and at least `6 px` label clearance from wires, dashed enclosures, and op-amp triangles.
3. **Labeled Theoretical Curves (`scripts/verbose_plot_helpers.py`):**
   - Plot mathematical sensor curves with Matplotlib at high DPI (`200–220 DPI`), clearly labeling the X axis as `Independent Variable: ...` and the Y axis as `Dependent Variable: ...`, highlighting operating points and nonlinear thresholds.
   - **Never embed editorial analogy comics.**

---

## 5. Typography, Containers & KaTeX/HTML Guardrails

1. **Type Hierarchy & Page Geometry (`League Spartan`):**
   - Portrait A4 (`11–13 mm` margins) with running document title header and centered `Page X of Y` footer; A4 Landscape (`5–7 mm` margins) for pull-out tables and compact 2-page cheat sheets.
   - Body prose: `9.5–10 pt` (`line-height: 1.38`), `H1: 15 pt`, `H2: 12.5–14 pt`, `H3: 11–12 pt`, `H4: 10.5 pt`. Reserve `6–7.5 pt` typography strictly for compact landscape appendices and dedicated 2-page cheat sheets.
2. **Five Semantic External-Titled Container Themes (`badge_box`):**

| Badge Pill Example | Theme Key | Purpose |
| :--- | :--- | :--- |
| `EXAM QUESTION` / `EXAM TIPS` | `"amber"` | Verbatim past exam prompts and high-yield exam pitfalls |
| `GOVERNING EQUATIONS` | `"purple"` | Centered LaTeX formulas plus plain-words variable & data-flow breakdown |
| `EXAM CALCULATION` / `WORKED SOLUTION` | `"green"` | Complete step-by-step numerical derivations and verification outputs |
| `IN EVERYDAY WORDS` / `KEY TAKEAWAY` | `"blue"` | Direct plain-language explanations and design intuition |
| `PROCEDURE` / `DESIGN RULES` | `"teal"` | Multi-step protocols, WSN/system criteria, and reusable design playbooks |

3. **Unbreakable Blocks & Pagination:** Keep `.badge-box-wrap`, `.fig-wrap`, and compact callout tables unbreakable (`break-inside: avoid; page-break-inside: avoid;`) so titles and headings never orphan from their content, and verify multi-row tables do not leave single orphan rows on trailing pages.
4. **KaTeX & HTML Escape Discipline (Critical):**
   - Always use Python raw strings (`r"""..."""`) for LaTeX HTML blocks to prevent broken `\t`, `\r`, `\b`, or `\f` escapes; double-escape row separators `\\` inside `\begin{bmatrix}...\end{bmatrix}`.
   - Brace degree exponents cleanly: write `\,{^{\circ}}\mathrm{C}` (never bare `\,^\circ\mathrm{C}`).
   - Never place math superscripts/exponents inside `\text{...}` (`^\circ`, `^{-1}` belong outside `\text{}`).
   - Use HTML `<em>...</em>` and `<strong>...</strong>` tags rather than raw Markdown `*...*` or `**...**`.
   - Set KaTeX `throwOnError: true` in every compiled HTML document.

---

## 6. Two-Pass Build, Automated Audit & `< 5 MB` Preview Compression

Use [scripts/verbose_guide_pdf.py](./scripts/verbose_guide_pdf.py) to compile HTML into publication-ready PDFs:

```python
from pathlib import Path
from verbose_guide_pdf import compile_two_pass_pdf, render_qa_pages

stats = compile_two_pass_pdf(
    title="Course Final Exam Study Guide",
    toc_builder=build_front_matter_with_placeholders,  # returns HTML with {{TOC:part1}}, ...
    body_html=main_chapters_and_appendices_html,
    toc_markers=[("part1", "Part 1:"), ("appendix", "PULL-OUT EXAM APPENDIX")],
    out_html=Path("Guide.html"),
    out_pdf=Path("Guide.pdf"),
    compress_under_bytes=4_950_000,
    keep_fullres=True,
)
```

### Mandatory Pre-Delivery Verification Checklist
1. **`audit_pdf` Passes:** `raw_dollar_pages == []`, `raw_star_pages == []`, `sparse_pages == []` (`< 100` chars), exact Page 1 TOC page match for every main chapter, and verified portrait vs. landscape page geometry.
2. **Preview Size Budget (`< 5 MB`):** When uncompressed Chrome PDF exceeds `4,950,000` bytes (typical for 50–120+ page guides rich with photos/plots), `compile_two_pass_pdf` automatically preserves `*_fullres.pdf` for print and writes a `< 5 MB` Ghostscript-compressed preview PDF (`DCTEncode`, Bicubic image downsampling, vector text/math untouched).
3. **Mandatory Visual QA (`read_file`):** Render key pages (Page 1 TOC, sample 2-page device spreads, `EXAM QUESTION` pages, project pages, and landscape appendix pages) via `render_qa_pages(...)` and inspect the PNGs with `read_file` to verify zero KaTeX breakage, zero overlapping circuit labels, zero orphan table rows, and clean margins before delivering.
