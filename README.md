# Verbose Study Guide (Antigravity Plugin)

A portable Antigravity plugin (`v1.0.0`) for building exhaustive, exam-grade textbook guides, worked past-exam compendiums, and dense circuit/system quick-reference sheets.

## `verbose-study-guide` vs. `simple-study-guide`

| Feature | [`simple-study-guide`](https://github.com/EvanDSiever/simple-study-guide) | `verbose-study-guide` |
| :--- | :--- | :--- |
| **Primary Goal** | Short intuitive conceptual explainers | Multi-chapter course textbooks, past-exam guides, device encyclopedias |
| **Explanation Voice** | Extended everyday round-number analogies + editorial comics | **Direct everyday-to-technical multi-paragraph prose** (no forced analogies or comics) |
| **Table of Contents** | None (starts straight on Topic 1) | **Page 1 Main-Chapters-Only TOC** via 2-pass exact page discovery |
| **Visual Sizing & Style** | Inline analogy comics + full-page landscape diagrams | **Full-width** photos, planar zero-crossing SVG circuits, labeled theoretical curves |
| **Exam Support** | End checklist & worked example boxes | Verbatim **amber `EXAM QUESTION` boxes**, step-by-step math, Master Formula Sheet, A4 Landscape Pull-Out Matrix |
| **Preview Size Control** | Single high-res PDF output | Auto **Ghostscript `< 5 MB` compression** for preview + preserved `_fullres.pdf` for print |

## Bundled Scripts & Offline Assets
- `skills/verbose-study-guide/scripts/verbose_guide_pdf.py`: Offline `League Spartan` + `KaTeX` CSS/JS loaders, semantic `badge_box` builder (`amber`, `purple`, `green`, `blue`, `teal`), `build_simple_toc`, A4 portrait/landscape stylesheets, 2-pass exact TOC PDF compiler (`compile_two_pass_pdf`), PyMuPDF quality auditor (`audit_pdf`), Ghostscript `< 5 MB` preview compressor (`compress_pdf_under_limit`), and QA PNG renderer (`render_qa_pages`).
- `skills/verbose-study-guide/scripts/svg_circuit_primitives.py`: Zero-crossing planar vector SVG schematic primitives (`resistor_h/v/diag`, `cap_h/v`, `diode_h/v`, `opamp`, `vcc`, `gnd`, `dot`, `pin`, `wire`, `box`) for crystal-clear electrical & signal-conditioning diagrams.
- `skills/verbose-study-guide/scripts/verbose_plot_helpers.py`: Full-width Matplotlib theoretical curve helpers (`create_fullwidth_curve`, `style_axes`, `annotate_point`, `save_plot`) enforcing explicit independent/dependent variable axis labels.
- `skills/verbose-study-guide/assets/`: Bundled `League Spartan` `.otf` font family and complete offline `KaTeX` distribution (`katex.min.js`, `auto-render.js`, `katex.min.css`, and fonts).

## Sync Across Devices with Git

Global Antigravity plugins live under `~/.gemini/config/plugins/`. To install or sync this plugin on another machine:

```bash
# On a machine where already installed:
cd ~/.gemini/config/plugins/verbose-study-guide
git pull

# On a new machine (macOS / Linux / WSL):
mkdir -p ~/.gemini/config/plugins
git clone https://github.com/EvanDSiever/verbose-study-guide.git ~/.gemini/config/plugins/verbose-study-guide
```

On Windows (PowerShell outside WSL), clone into `%USERPROFILE%\.gemini\config\plugins\verbose-study-guide`.
