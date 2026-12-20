# Building sprint PDFs — template and font rule

Template: `build_phys001.py` in this folder. For a new sprint, copy it, change
UUID / LABEL / TITLE / SPRINT / OUT / QR_PNG, keep everything else — especially
the font registration and the missing-glyph audit. Run with the venv:
`hidden_files/.venv/bin/python hidden_files/build_<sprint>.py`
(reportlab, qrcode, opencv, pymupdf are installed there).

## The black-box bug (2026-12-11)

First PHYS-001 build used ReportLab built-in Times-Roman/Helvetica/Courier.
Their limited charset has no glyphs for superscripts ⁻ ⁰ ⁴ ⁵ ⁶ ⁷ ⁸ ⁹ ⁺ ⁿ ˣ ᵐ ᵗ,
subscripts ₀ ₁ ₂, ĵ, Δ, Ω (19 characters in PHYS-001), so they printed as
black boxes: "10■² = 0.01", "10■■" for 10⁻⁶. ² and ³ exist in Latin-1, which
made some exponents look half-right.

## Rule

- Embed a Unicode TTF family: DejaVu Serif (body), DejaVu Sans (headings),
  DejaVu Sans Mono (code/UUID), from `/usr/share/fonts/truetype/dejavu/`.
  Verified 2026-12-11 to cover all 42 non-ASCII characters used in PHYS-001.
  Noto Serif/Sans miss − √ ≈ ≠ ≤ ≥; Liberation misses ⁰ ⁺ ⁻ — do not use them
  for body text. No DejaVu Serif/Sans italic is installed; italic maps to
  regular, bold-italic to bold (registerFontFamily in the template).
- Never use built-in Times-Roman/Helvetica/Courier for any visible text,
  including bullets (set bulletFontName) and header/footer canvas text.
  (ReportLab may still list an unused Helvetica resource; check text spans,
  not just `pdffonts`, if in doubt.)
- Before uploading: the template's audit collects every non-ASCII character
  from the sprint's Markdown sources and asserts every embedded font covers
  it — build fails loudly instead of printing boxes. After building, extract
  text (pdftotext/PyMuPDF), confirm zero ■/U+FFFD and that symbol counts
  match the sources, render the cover + evaluation pages and decode the QR
  back to the exact sprint UUID.
- Spec unchanged: A4, black and white, two columns throughout, body 10pt,
  section titles 12pt, one PDF per sprint, QR of the UUID on cover and
  evaluation. Note DejaVu is wider than Times: PHYS-001 went 25 → 29 pages
  on the font fix alone. That is expected, not a spec change.

## Math typesetting rule (2026-12-11, weird-integrals bug)

Sources write math in plain-text/LaTeX-ish notation: `∫_a^b`, `Σ_{n=1}^∞`,
`k_B`, `e^(−x)`, `\omega`, `\frac{..}{..}`. The first builds printed that
literally ("∫_a^c f dx", user screenshot). `build_sprint.py` `inline()` now
converts it: `_x`/`_{...}` → subscript, `^x`/`^{...}`/`^(...)` → superscript
(ReportLab `<sub>`/`<super>`), Unicode-subscript limits (`∫₀^∞`), spelled
Greek (`theta_s` → θ with subscript s), common LaTeX commands (`\omega`,
`\int`, `\frac`, `\sqrt`, `\text`, `\mathbf`, `pmatrix`, `\quad`, `\|`),
`<A>` → ⟨A⟩, `x*` fixed point → superscript asterisk. Code spans are
protected: `solve_ivp`, `rk4_step`, `default_rng` stay literal. Math symbols
∫ Σ Π √ ∛ ∂ ∇ ∞ ∝ ∈ ∠ ⟨ ⟩ are set in **Noto Sans Math**
(`/usr/share/fonts/truetype/noto/NotoSansMath-Regular.ttf`, ~12pt in 10pt
body, smaller inside sub/superscripts); DejaVu remains body/heading font
(Noto Sans Math lacks ·, ħ, ℏ — never set body text in it). The glyph audit
checks DejaVu faces against every source character and Noto Sans Math
against the math symbols. Before uploading, extracted PDF text must contain
zero `∫_`, zero ■/U+FFFD, zero literal `^`/`\`, and `_` only inside code
identifiers. All 54 sprints PHYS-001–054 were rebuilt and re-uploaded with
this pipeline on 2026-12-11 (1649 → 1646 pages; QR cover+evaluation
re-verified 54/54). PHYS-055+ must use this builder from the start.
`build_phys001.py` is now a thin wrapper around `build_sprint.py`.

## Display-style limits rule (2026-12-11, user screenshots)

Integral/sum/product limits must be DISPLAY style: upper limit centered
ABOVE the ∫/Σ/Π symbol, lower limit centered BELOW it — never side
sub/superscripts. Side style made ∫₂⁵ read as "∫ 2⁵" and ∫₀¹² read as
"∫o12"; the expressions were correct, only the placement was misleading.
`build_sprint.py` `_extract_limits()` intercepts every ∫/Σ/Π with limits
(`∫_a^b`, `∫_{−∞}^{∞}`, `∫₀⁵`, `Σ_{n=1}^∞`, single-limit `∫_C`, `Σ_i`, …)
before the generic sub/superscript conversion and renders a stacked inline
image fragment (`_limit_fragment`, cached in `hidden_files/math-frags/`,
Noto Sans Math symbol + DejaVu limit text at ~6.4pt, complicated limits
with their own sub/superscripts supported). Paragraphs containing a
fragment get leading 21.5 + extra space before/after (`_para`); tables
containing fragments get 9/10pt top/bottom cell padding — without this
the stack overlaps neighbouring lines/cell borders. Integrals without
limits stay a plain ∫. Note: limits inside fragments do not appear in
extracted PDF text. All 54 sprints rebuilt/re-uploaded (same Drive IDs)
2026-12-11: 1646 → 1661 pages, zero literal `∫_`/`^`/`\`/■, QR
cover+evaluation re-verified 54/54. PHYS-055+ inherits this via the builder.

## Explicit-argument rule (2026-12-11, user screenshot)

Always write the function's argument explicitly, matching the differential:
`∫ f(x) dx`, `∫ f(t) dt`, `∫ [f(x) + g(x)] dx`, `∫ f(x, y) dA`,
`∫ f(x, y, z) dV` — never bare `∫ f dx` shorthand. The user correctly
reasoned that ∫ f(x) dx and ∫ f(y) dx differ when y is constant w.r.t. x;
for a learner the bare form hides exactly that. Same in property tables,
comparison tests (∫g(x) dx converges), f′(x)/f(x) patterns, and early
material generally. Bare f remains fine where it names the function itself
("f is continuous", "the function f", ∇f operator) and for physical
quantities that are not functions of the differential alone (∫p dV in
thermodynamics, ∫F·dr, ∫u dV field energy). Fixed 2026-12-11 in
PHYS-003/005/006/007/009/010/053 (74 replacements), rebuilt and
re-uploaded same Drive IDs; PHYS-055+ must follow this from the start.

## Stacked-fraction rule (2026-12-11, user screenshots)

Display equations (`$$...$$`) must typeset division as a stacked fraction:
`g(r) = G M / r² = μ / r²` prints as GM over r² and μ over r², not
single-line. Inline prose keeps the slash (g = F/m, units N/kg and m/s² in
sentences) unless the block contains ∫/Σ/Π (see below), as do exponent slashes (`e^(−t/RC)`, `(3π²n)^(2/3)`) and unit
slashes after a numeric value (`0.0339 m/s²`, `8.99 × 10⁹ N·m²/C²`).
`build_sprint.py` `_extract_fractions()` runs only for display equations:
numerator is the product term left of the slash (GM, m v², x² exp(x)),
denominator the factor term right of it (r², 2m, sin θ, ∂x²), stopping at
+, −, =, commas, explicit ×/· on the right, and ∫/Σ/Π operators (whose
limits are skipped, so Σ_i k Q_i / r_i fractions only k Q_i over r_i).
Derivative fractions keep only the derivative in the numerator
(μΔx ∂²y/∂t² = μΔx times ∂²y over ∂t²), a parenthesised prefactor before ×
stays outside ((μ₀/4π) × I ds sin θ / r²), nested fractions recurse, and
groups holding a fraction get tall thin parentheses / sqrt vinculum.
Rendered as stacked image fragments like the display-style limits;
paragraph leading grows to fit the tallest fragment. Plain Greek names in
display equations (epsilon, mu, alpha, sigma) print as symbols, and plain
`sqrt(` prints as √(. Audit 2026-12-11 over all 647 display equations in
PHYS-001–054: 713 stacked fractions, remaining extracted slashes only units
and exponents, zero ■/literal `^`/`\`. Sample PHYS-018 rebuilt locally and
proofed (`hidden_files/phys018-fraction-proof.png`, 31 pages, QR verified);
He chose display equations only, then extended it the same day (screenshot
of (1/π)[∫₀^π sin(nt) dt]): any block containing ∫/Σ/Π already has tall
lines, so its divisions stack too. `_math_segment` enables fractions when
the block contains ∫/Σ/Π, with prose=True parsing: English words, sentence
punctuation, markdown emphasis and quotes bound the span, and unit ratios
(L/min, A/m, C/m, N·m²/C²) stay in slash form. Audit over all 461 such
blocks in PHYS-001–054: 1,240 stacked fractions, no English/unit false
positives. All 54 PDFs rebuilt and re-uploaded to the same Drive files on
2026-12-11 (1,662 → 1,680 → 1,711 pages, zero ■/literal `^`/`\`, 108/108
cover+evaluation QR codes decode to the exact UUID, Drive folder verified:
54 PDFs, no duplicates).
