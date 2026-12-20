#!/usr/bin/env python3
r"""Build a sprint sprint PDF: A4, B&W, two columns, body 10pt, section titles 12pt.

REUSABLE TEMPLATE for future sprints: copy this script, change UUID/LABEL/TITLE/
SPRINT/OUT, keep the font registration and missing-glyph audit below unchanged.

MATH RULE (learned 2026-12-11, weird-integrals bug): sources write math in
plain-text/LaTeX-ish notation (∫_a^b, Σ_{n=1}^∞, k_B, e^(−x), \omega, \frac).
inline() below converts _sub / ^super / _{...} / ^{...} / ^(...) and common
LaTeX commands into typeset ReportLab <sub>/<super> and Unicode symbols, and
sets ∫ΣΠ√∂∇∞ etc. in Noto Sans Math. NEVER let literal ∫_a^b reach the PDF.
Code spans are protected (solve_ivp stays literal). Verify extracted text has
no "∫_" and no leftover _/^ outside code identifiers before uploading.

FRACTION RULE (2026-12-11, user screenshots): display equations ($$...$$)
typeset division as a stacked fraction (GM over r²), never single-line
GM / r². Inline prose keeps the slash — except a block that already has
an integral/sum/product (tall lines from display-style limits): there division
also stacks ((1/π)[∫₀^π sin(nt) dt] prints 1 over π), since the line
height is already paid. See _extract_fractions.

LIMIT RULE (2026-12-11, user screenshot): integral/sum/product limits are
DISPLAY style — upper limit centered ABOVE the ∫/Σ/Π symbol, lower limit
centered BELOW it, never side sub/superscripts (side style made ∫₂⁵ read as
∫ 2⁵). Implemented as stacked inline image fragments (see _limit_fragment);
paragraphs containing one get increased leading so lines do not overlap.

FONT RULE (learned 2026-12-11, black-box bug): NEVER use ReportLab built-in
Times-Roman/Helvetica/Courier for textbook PDFs. Their limited charset lacks
superscripts (⁻ ⁰ ⁴ ⁵ ⁶ ⁷ ⁸ ⁹), Greek (θ π Δ Ω), √, ≈, subscripts (₀ ₁ ₂), etc.,
which render as black boxes (■). Embed a Unicode TTF family instead — here
DejaVu Serif (body) + DejaVu Sans (headings) + DejaVu Sans Mono (code/UUID),
the installed family verified to cover every character used. DejaVu has no
italic face installed on this system, so italic/bold-italic map to
regular/bold. The audit below fails the build if any character in the
Markdown sources is missing from any embedded font — run it before upload.
"""
import html, re, sys
from pathlib import Path
import qrcode
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, PageBreak, FrameBreak, Image, Table, TableStyle,
                                KeepTogether, HRFlowable)
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# --- Embed Unicode fonts (see FONT RULE above) ---
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
FONTS = {
    "DejaVuSerif": "DejaVuSerif.ttf",
    "DejaVuSerif-Bold": "DejaVuSerif-Bold.ttf",
    "DejaVuSans": "DejaVuSans.ttf",
    "DejaVuSans-Bold": "DejaVuSans-Bold.ttf",
    "DejaVuSansMono": "DejaVuSansMono.ttf",
    "DejaVuSansMono-Bold": "DejaVuSansMono-Bold.ttf",
    "DejaVuSansMono-Oblique": "DejaVuSansMono-Oblique.ttf",
    "DejaVuSansMono-BoldOblique": "DejaVuSansMono-BoldOblique.ttf",
}
for _name, _file in FONTS.items():
    pdfmetrics.registerFont(TTFont(_name, str(FONT_DIR / _file)))
# Math symbols (∫ Σ Π √ ∂ ∇ ∞ ...) are set in Noto Sans Math, slightly larger.
MATH_FONT = "NotoSansMath"
pdfmetrics.registerFont(TTFont(MATH_FONT, "/usr/share/fonts/truetype/noto/NotoSansMath-Regular.ttf"))
MATH_SYMBOLS = "∫ΣΠ√∛∂∇∞∝∈∠⟨⟩"
# No DejaVu Serif/Sans italic installed: map italic->regular, boldItalic->bold.
pdfmetrics.registerFontFamily("DejaVuSerif", normal="DejaVuSerif",
                              bold="DejaVuSerif-Bold", italic="DejaVuSerif",
                              boldItalic="DejaVuSerif-Bold")
pdfmetrics.registerFontFamily("DejaVuSans", normal="DejaVuSans",
                              bold="DejaVuSans-Bold", italic="DejaVuSans",
                              boldItalic="DejaVuSans-Bold")
pdfmetrics.registerFontFamily("DejaVuSansMono", normal="DejaVuSansMono",
                              bold="DejaVuSansMono-Bold", italic="DejaVuSansMono-Oblique",
                              boldItalic="DejaVuSansMono-BoldOblique")

import json
ROOT = Path(__file__).resolve().parent.parent  # personalized-textbooks/
# Usage: build_sprint.py <sprint_dir>  where sprint_dir contains sprint.json
# {"uuid","label","title","node_id","filename"}
SPRINT = Path(sys.argv[1]).resolve()
CFG = json.loads((SPRINT / "sprint.json").read_text())
UUID, LABEL, TITLE = CFG["uuid"], CFG["label"], CFG["title"]
NODE_ID = CFG["node_id"]
OUT = SPRINT / CFG["filename"]
QR_PNG = ROOT / "hidden_files" / f"{LABEL.lower()}-qr.png"

# --- Missing-glyph audit: fail loudly instead of printing black boxes ---
def audit_glyphs():
    chars = set("•—–")  # characters used by this script itself
    for p in sorted((SPRINT / "topics").glob("*.md")):
        text = p.read_text()
        assert "■" not in text and "\ufffd" not in text, f"tofu char in source {p.name}"
        chars.update(ch for ch in text if ord(ch) > 127)
    problems = []
    _math_cmap = pdfmetrics.getFont(MATH_FONT).face.charToGlyph
    _math_missing = [ch for ch in MATH_SYMBOLS if ch in chars and ord(ch) not in _math_cmap]
    if _math_missing:
        problems.append(f"{MATH_FONT} missing: {_math_missing}")
    for name in FONTS:
        face = pdfmetrics.getFont(name).face
        cmap = getattr(face, "charToGlyph", {})
        missing = sorted(ch for ch in chars if ord(ch) not in cmap)
        if missing:
            problems.append(f"{name} missing: " +
                            ", ".join(f"{ch!r} U+{ord(ch):04X}" for ch in missing))
    assert not problems, "Missing glyphs would render as black boxes:\n" + "\n".join(problems)
    print(f"Glyph audit OK: {len(chars)} non-ASCII chars covered by all {len(FONTS)} embedded fonts: "
          + "".join(sorted(chars)))

audit_glyphs()

# --- QR generate + verify by decoding back ---
img = qrcode.make(UUID, border=4, error_correction=qrcode.constants.ERROR_CORRECT_Q)  # default M sometimes undecodable by OpenCV for some UUIDs
img.save(QR_PNG)
import cv2
det = cv2.QRCodeDetector()
data, pts, _ = det.detectAndDecode(cv2.imread(str(QR_PNG)))
assert data == UUID, f"QR decode mismatch: {data!r} != {UUID!r}"
print(f"QR verified: decodes to {data}")

W, H = A4
MARGIN = 13*mm
GUTTER = 6*mm
COLW = (W - 2*MARGIN - GUTTER) / 2
TOP = H - 16*mm
BOTH = 14*mm
COLH = TOP - BOTH

body = ParagraphStyle('body', fontName='DejaVuSerif', fontSize=10, leading=13.2,
                      alignment=TA_JUSTIFY, spaceAfter=5,
                      bulletFontName='DejaVuSerif', bulletFontSize=10)
h1 = ParagraphStyle('h1', fontName='DejaVuSans-Bold', fontSize=12, leading=14.5,
                    spaceBefore=8, spaceAfter=6, keepWithNext=1)
h2 = ParagraphStyle('h2', fontName='DejaVuSans-Bold', fontSize=10, leading=12.5,
                    spaceBefore=8, spaceAfter=4, keepWithNext=1)
eq = ParagraphStyle('eq', parent=body, alignment=TA_CENTER, spaceBefore=3, spaceAfter=6,
                    fontName='DejaVuSerif')
bullet = ParagraphStyle('bullet', parent=body, leftIndent=12, firstLineIndent=0,
                        bulletIndent=4, spaceAfter=3, alignment=TA_LEFT)
small = ParagraphStyle('small', parent=body, fontSize=8.5, leading=10.5, alignment=TA_LEFT)
cell = ParagraphStyle('cell', parent=body, fontSize=9, leading=11, alignment=TA_LEFT, spaceAfter=0)
cellh = ParagraphStyle('cellh', parent=cell, fontName='DejaVuSans-Bold')
cover_t = ParagraphStyle('covert', fontName='DejaVuSans-Bold', fontSize=12, leading=15, spaceAfter=6)
mono = ParagraphStyle('mono', fontName='DejaVuSansMono', fontSize=8.2, leading=10.5, alignment=TA_LEFT, spaceAfter=5)

_GREEK = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "Delta": "Δ",
    "epsilon": "ε", "varepsilon": "ε", "zeta": "ζ", "eta": "η", "theta": "θ",
    "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π",
    "rho": "ρ", "sigma": "σ", "Sigma": "Σ", "tau": "τ", "phi": "φ",
    "varphi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω", "Omega": "Ω",
    "Gamma": "Γ", "Phi": "Φ", "Xi": "Ξ",
}
_LATEX = dict(_GREEK, **{
    "int": "∫", "sum": "Σ", "prod": "Π", "partial": "∂", "nabla": "∇",
    "infty": "∞", "approx": "≈", "times": "×", "propto": "∝", "pm": "±",
    "mp": "∓", "leq": "≤", "geq": "≥", "neq": "≠", "equiv": "≡",
    "langle": "⟨", "rangle": "⟩", "Rightarrow": "⇒", "rightarrow": "→",
    "cdots": "…", "ldots": "…", "hbar": "ħ", "in": "∈", "angle": "∠",
    "sin": "sin", "cos": "cos", "tan": "tan", "ln": "ln", "log": "log",
    "exp": "exp", "lim": "lim", "min": "min", "max": "max", "det": "det",
})
_SUB_UNI = str.maketrans("₀₁₂₃₄₅₆₇₈₉₊₋₌ₑₓₖₙₚₛₜᵢᵣⱼ", "0123456789+−=exknpstirj")
_KEEP_SNAKE = ("solve_ivp", "default_rng", "rk4_step", "numpy.__version__")

def _balanced(s, i):
    """s[i] == '(' -> (inner, index_after_close) or (None, i)."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '(':
            depth += 1
        elif s[j] == ')':
            depth -= 1
            if depth == 0:
                return s[i+1:j], j + 1
    return None, i

def _latex(s):
    # pmatrix -> [a, b; c, d]
    def _mat(m):
        rows = [r.strip() for r in m.group(1).split(r'\\')]
        return "[" + "; ".join(", ".join(c.strip() for c in r.split('&')) for r in rows) + "]"
    s = re.sub(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}', _mat, s, flags=re.S)
    # \frac{A}{B} / \tfrac / \sqrt{A} / \text{A} / \mathbf{A} (simple, non-nested braces)
    for _ in range(4):
        s2 = re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', r'(\1)/(\2)', s)
        s2 = re.sub(r'\\sqrt\{([^{}]*)\}', r'√(\1)', s2)
        s2 = re.sub(r'\\text\{([^{}]*)\}', r'\1', s2)
        s2 = re.sub(r'\\mathbf\{([^{}]*)\}', r'**\1**', s2)
        s2 = re.sub(r'\\(?:left|right)(?=[()\[\]|])', '', s2)
        if s2 == s:
            break
        s = s2
    s = s.replace(r'\qquad', '    ').replace(r'\quad', '  ')
    s = s.replace(r'\,', ' ').replace(r'\ ', ' ').replace(r'\|', '|')
    s = s.replace(r'\{', '{').replace(r'\}', '}').replace(r'\\', '; ')
    s = re.sub(r'\\([A-Za-z]+)', lambda m: _LATEX.get(m.group(1), m.group(1)), s)
    return s

def _scripts(s):
    """Convert _x / _{...} / ^x / ^{...} / ^(...) to <sub>/<super> (s already escaped)."""
    # braced sub/superscripts first (content may itself contain _x / ^x)
    for _ in range(3):
        s2 = re.sub(r'_\{([^{}]+)\}', lambda m: '<sub>' + _scripts(m.group(1)) + '</sub>', s)
        s2 = re.sub(r'\^\{([^{}]+)\}', lambda m: '<super>' + _scripts(m.group(1)) + '</super>', s2)
        if s2 == s:
            break
        s = s2
    # ^(balanced exponent) -> superscript, parens dropped
    out, i = [], 0
    while i < len(s):
        if s[i] == '^' and i + 1 < len(s) and s[i+1] == '(':
            inner, j = _balanced(s, i + 1)
            if inner is not None:
                out.append('<super>' + _scripts(inner) + '</super>'); i = j; continue
        out.append(s[i]); i += 1
    s = ''.join(out)
    # Unicode-subscript limit followed by ^ : ∫₀^∞ -> ∫<sub>0</sub><super>∞</super>
    s = re.sub(r'([₀₁₂₃₄₅₆₇₈₉₊₋₌ₑₓₖₙₚₛₜᵢᵣⱼ]+)(?=\^)',
               lambda m: '<sub>' + m.group(1).translate(_SUB_UNI) + '</sub>', s)
    # plain ^token : ^2 ^x ^0.4 ^∞ ^π ^-3
    s = re.sub(r'\^(-?\d+(?:\.\d+)?|[A-Za-z∞πγβν])', r'<super>\1</super>', s)
    # concatenated products V_rmsI_rms, A_yB_y, p_1V_1 ... -> split before 2nd factor
    s = re.sub(r'_(rms|eff|max|min|total|enc|net|free|avg|inf|eq|cm|nm|xx|yy|zz|xy|yx|ij|[A-Za-z0-9])([A-Z])(?=_)',
               r'_\1 \2', s)
    s = s.replace('_wire_inward', '_{wire,inward}')
    s = re.sub(r'_\{([^{}]+)\}', lambda m: '<sub>' + m.group(1) + '</sub>', s)
    # log _10 style (space before subscript digits)
    s = re.sub(r'(?<=\w) _(\d+)', r'<sub>\1</sub>', s)
    # subscript in parentheses: σ_(X+Y), A_(n+1)
    out, i = [], 0
    while i < len(s):
        if s[i] == '_' and i + 1 < len(s) and s[i+1] == '(':
            inner, j = _balanced(s, i + 1)
            if inner is not None:
                out.append('<sub>' + _scripts(inner) + '</sub>'); i = j; continue
        out.append(s[i]); i += 1
    s = ''.join(out)
    # superscript angle bracket: e^⟨X⟩
    s = re.sub(r'\^(⟨[^⟩]+⟩)', r'<super>\1</super>', s)
    # plain _token subscripts after any base (letter, Greek, **F**, θ', μ°, ⟨v⟩, I²...);
    # protect snake_case code identifiers
    def _sub(m):
        base, token = m.group(1), m.group(2)
        if base in ('solve', 'default', 'rk4') or base.endswith('__'):
            return m.group(0)
        return base + '<sub>' + token + '</sub>'
    s = re.sub(r'([A-Za-z]+|[^\sA-Za-z_])_([A-Za-z0-9α-ωΑ-Ω]+(?:,[A-Za-z0-9]+)?)', _sub, s)
    # chained subscripts merge: <sub>from</sub>_normal -> <sub>from,normal</sub>
    for _ in range(3):
        s2 = re.sub(r'</sub>_([A-Za-z0-9]+)', r',\1</sub>', s)
        if s2 == s:
            break
        s = s2
    return s

# --- Display-style limits: stacked fragments (upper above, lower below) ---
_SUP_UNI = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿˣ", "0123456789+-=()nx")
_SUB_CHARS = "₀₁₂₃₄₅₆₇₈₉₊₋₌ₑₓₖₙₚₛₜᵢᵣⱼ"
_SUP_CHARS = "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿˣ"
_LIMIT_RE = re.compile(
    r'([∫ΣΠ])'
    r'(?:_\{([^{}]+)\}|_([A-Za-z]+(?:,[A-Za-z]+)?|\d+(?:\.\d+)?|[α-ωΑ-Ω])'
    r'|([' + _SUB_CHARS + r']+))?'
    r'(?:\^\{([^{}]+)\}|\^\(([^()]*)\)'
    r'|\^(-?\d+(?:\.\d+)?|[A-Za-z∞α-ωΑ-Ω])'
    r'|([' + _SUP_CHARS + r']+))?')
_FRAG_DIR = ROOT / "hidden_files" / "math-frags"
_FRAG_DIR.mkdir(exist_ok=True)
_PIL_FONTS = {}

def _pil_font(math, size_px):
    key = (math, size_px)
    if key not in _PIL_FONTS:
        from PIL import ImageFont
        path = ("/usr/share/fonts/truetype/noto/NotoSansMath-Regular.ttf" if math
                else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
        _PIL_FONTS[key] = ImageFont.truetype(path, size_px)
    return _PIL_FONTS[key]

def _limit_segments(s):
    """Split a limit expression into (text, level) runs; level -1 sub, 0, +1 sup."""
    s = s.replace('**', '').replace('*', '')
    segs, buf, i = [], [], 0
    def flush():
        if buf:
            segs.append((''.join(buf), 0)); buf.clear()
    while i < len(s):
        ch = s[i]
        if ch in '_^' and i + 1 < len(s):
            flush()
            level = -1 if ch == '_' else 1
            if s[i+1] == '{':
                j = s.find('}', i + 2)
                if j > 0:
                    segs.append((s[i+2:j], level)); i = j + 1; continue
            if s[i+1] == '(':
                inner, j = _balanced(s, i + 1)
                if inner is not None:
                    segs.append((inner, level)); i = j; continue
            m = re.match(r'-?[A-Za-z0-9α-ωΑ-Ω∞]+(?:,[A-Za-z0-9]+)?', s[i+1:])
            if m:
                segs.append((m.group(0), level)); i += 1 + len(m.group(0)); continue
            buf.append(ch); i += 1; continue
        if ch in _SUB_CHARS:
            flush(); j = i
            while j < len(s) and s[j] in _SUB_CHARS:
                j += 1
            segs.append((s[i:j].translate(_SUB_UNI), -1)); i = j; continue
        if ch in _SUP_CHARS:
            flush(); j = i
            while j < len(s) and s[j] in _SUP_CHARS:
                j += 1
            segs.append((s[i:j].translate(_SUP_UNI), 1)); i = j; continue
        if ch in '{}':
            i += 1; continue
        buf.append(ch); i += 1
    flush()
    return [(t, lv) for t, lv in segs if t]

def _limit_width_pt(segs, base_pt):
    """Width in points of a limit expression at base font size base_pt (4px/pt)."""
    w = 0.0
    for text, level in segs:
        size_px = round((base_pt if level == 0 else base_pt * 0.78) * 4)
        for ch in text:
            w += _pil_font(ch in MATH_SYMBOLS, size_px).getlength(ch) / 4
    return w

def _draw_limit(draw, segs, cx_px, baseline_px, base_pt):
    x = cx_px - _limit_width_pt(segs, base_pt) * 4 / 2
    for text, level in segs:
        size_px = round((base_pt if level == 0 else base_pt * 0.78) * 4)
        y = baseline_px + (-base_pt * 0.42 * 4 if level == 1
                           else base_pt * 0.22 * 4 if level == -1 else 0)
        for ch in text:
            f = _pil_font(ch in MATH_SYMBOLS, size_px)
            draw.text((x, y), ch, font=f, fill='black', anchor='ls')
            x += f.getlength(ch)

def _limit_fragment(symbol, lower, upper, msize):
    """Render symbol with limits above/below; return <img> markup for Paragraph.

    Sizes are in points, scaled from the 12pt-math-symbol body default.
    The image baseline offset (valign) puts the symbol centre on the math
    axis, ~2.5pt above the text baseline.
    """
    import hashlib
    from PIL import Image, ImageDraw
    scale = msize / 12.0
    sym_pt, lim_pt = 11.5 * scale, 6.4 * scale
    gap = 0.3 * scale
    sym_font = _pil_font(True, round(sym_pt * 4))
    sb = sym_font.getbbox(symbol)
    sym_w, sym_h = (sb[2] - sb[0]) / 4, (sb[3] - sb[1]) / 4
    rows = []
    if upper:
        rows.append(('upper', _limit_segments(upper)))
    rows.append(('symbol', None))
    if lower:
        rows.append(('lower', _limit_segments(lower)))
    lim_h = 8.6 * scale
    widths = [sym_w] + [_limit_width_pt(segs, lim_pt)
                         for kind, segs in rows if kind != 'symbol']
    width_pt = max(widths) + 1.6 * scale
    height_pt = sym_h + sum(lim_h + gap for kind, _ in rows if kind != 'symbol')
    key = hashlib.sha1(f"{symbol}|{lower}|{upper}|{msize}".encode()).hexdigest()[:16]
    path = _FRAG_DIR / f"frag-{key}.png"
    if not path.exists():
        img = Image.new('RGB', (max(1, round(width_pt * 4)),
                                max(1, round(height_pt * 4))), 'white')
        d = ImageDraw.Draw(img)
        cx, y = width_pt * 4 / 2, 0.0
        for kind, segs in rows:
            if kind == 'symbol':
                d.text((cx - sb[0] - sym_w * 4 / 2, y - sb[1]), symbol,
                       font=sym_font, fill='black')
                y += sym_h * 4
            else:
                _draw_limit(d, segs, cx, y + 6.4 * scale * 4, lim_pt)
                y += (lim_h + gap) * 4 if kind == 'upper' else lim_h * 4
                if kind == 'upper':
                    pass
            if kind == 'symbol' and lower:
                y += gap * 4
        img.save(path)
    depth = ((lim_h + gap) if lower else 0) + sym_h / 2 - 2.5 * scale
    return (f'<img src="{path}" width="{width_pt:.2f}" height="{height_pt:.2f}" '
            f'valign="{-depth:.2f}"/>')

def _extract_limits(s, msize):
    """Replace ∫/Σ/Π with limits by placeholders; return (text, [img markup])."""
    frags = []
    def repl(m):
        symbol = m.group(1)
        lower = m.group(2) or m.group(3)
        if m.group(4):
            lower = m.group(4).translate(_SUB_UNI)
        upper = m.group(5) or m.group(6) or m.group(7)
        if m.group(8):
            upper = m.group(8).translate(_SUP_UNI)
        if lower is None and upper is None:
            return symbol
        frags.append(_limit_fragment(symbol, lower, upper, msize))
        return f'\x02{len(frags) - 1}\x03'
    return _LIMIT_RE.sub(repl, s), frags


# --- Display fractions: stacked numerator/bar/denominator fragments ---
# Rule (2026-12-11, user screenshots): in display equations ($$...$$) a
# division is typeset as a stacked fraction, g(r) = GM over r², not the
# single-line GM / r². Inline prose keeps the slash (units m/s², ratios in
# sentences) so paragraph line height stays readable. Implemented like the
# display-style limits above: the fraction is rendered as a stacked image
# fragment and inlined in the Paragraph. Numerator = the product term to the
# left of the slash (GM, m v², x² exp(x)); denominator = the factor term to
# the right (r², 2m, sin θ, ∂x²), stopping at +, −, =, commas, explicit
# ×/· on the right, and ∫/Σ/Π operators. Slashes inside exponents and unit
# slashes after a numeric value (0.0339 m/s²) are left alone.
_PLACEHOLDER_RE = re.compile(r'\x04(\d+)\x05')
_FRAG_BOXES = {}
_FRAG_COUNTER = [0]
_FUNCTIONS = {"sin", "cos", "tan", "ln", "log", "exp", "lim", "det", "max",
              "min", "asinh", "sinh", "cosh", "tanh", "erf", "sec", "csc",
              "cot", "arcsin", "arccos", "arctan", "sqrt"}
_TEXT_WORDS = {"of", "the", "in", "at", "along", "any", "reversible", "path",
               "directed", "toward", "towards", "centre", "center", "average",
               "limit", "constant", "direction", "fixed", "series", "parallel",
               "units", "unit", "sum", "approaching", "receding", "perfect",
               "reflection", "complete", "absorption", "normal", "incidence",
               "change", "input", "output", "vector", "where", "with", "for",
               "and", "or", "is", "are", "to", "from", "by", "on", "per",
               "valid", "source", "monatomic", "diatomic", "ideal", "gas",
               "room", "temperature", "engine", "approaching", "receding"}
_UNITS = {"kg", "mol", "Hz", "Pa", "dB", "eV", "cm", "mm", "km", "m", "s",
          "N", "J", "W", "K", "A", "V", "C", "Ω", "T", "H", "F", "g", "L",
          "rad", "min", "h"}

def _register_box(box):
    _FRAG_COUNTER[0] += 1
    _FRAG_BOXES[_FRAG_COUNTER[0]] = box
    return f"\x04{_FRAG_COUNTER[0]}\x05"

def _expand_key(s):
    return _PLACEHOLDER_RE.sub(
        lambda m: _FRAG_BOXES[int(m.group(1))]["path"].name, s)

def _draw_segments_at(draw, segs, x_px, baseline_px, base_pt):
    x = x_px
    for text, level in segs:
        size_px = round((base_pt if level == 0 else base_pt * 0.78) * 4)
        y = baseline_px + (-base_pt * 0.42 * 4 if level == 1
                           else base_pt * 0.22 * 4 if level == -1 else 0)
        for ch in text:
            f = _pil_font(ch in MATH_SYMBOLS, size_px)
            draw.text((x, y), ch, font=f, fill='black', anchor='ls')
            x += f.getlength(ch)
    return x - x_px

def _matching_close(s, i):
    pairs = {'(': ')', '[': ']', '{': '}', '⟨': '⟩'}
    if s[i] == '|':
        j = s.find('|', i + 1)
        return j if j > i else None
    if s[i] not in pairs:
        return None
    depth = 0
    for j in range(i, len(s)):
        if s[j] == s[i]:
            depth += 1
        elif s[j] == pairs[s[i]]:
            depth -= 1
            if depth == 0:
                return j
    return None

def _trailing_exponent(s, i):
    """Exponent text at s[i:] (^x, ^{...}, ^(...), unicode superscripts)."""
    if i < len(s) and s[i] == '^':
        if i + 1 < len(s) and s[i + 1] in '({':
            j = _matching_close(s, i + 1)
            if j is not None:
                return s[i + 2:j].replace('\x06', '/'), j + 1
        m = re.match(r'\^(-?[A-Za-z0-9]+)', s[i:])
        if m:
            return m.group(1), i + len(m.group(0))
    m = re.match('[' + _SUP_CHARS + ']+', s[i:])
    if m:
        return m.group(0).translate(_SUP_UNI), i + len(m.group(0))
    return None, i

def _box_items(s):
    """Split box text into text / placeholder / tall-paren / sqrt items."""
    items, i, buf = [], 0, []
    def flush():
        if buf:
            items.append(('text', ''.join(buf), None)); buf.clear()
    while i < len(s):
        m = _PLACEHOLDER_RE.match(s, i)
        if m:
            flush()
            exp, j = _trailing_exponent(s, m.end())
            items.append(('frag', int(m.group(1)), exp)); i = j; continue
        if s[i] == '√' and i + 1 < len(s) and s[i + 1] == '(':
            j = _matching_close(s, i + 1)
            if j is not None and _PLACEHOLDER_RE.search(s[i + 2:j]):
                flush(); items.append(('sqrt', s[i + 2:j], None)); i = j + 1
                continue
        if s[i] in '([{⟨|':
            j = _matching_close(s, i)
            if j is not None and _PLACEHOLDER_RE.search(s[i + 1:j]):
                flush()
                exp, k = _trailing_exponent(s, j + 1)
                items.append(('paren', (s[i], s[i + 1:j], s[j]), exp)); i = k
                continue
        buf.append(s[i]); i += 1
    flush()
    return items

def _paren_width_pt(ch, height_pt):
    if ch == '|':
        return 2.2
    if ch in '[]':
        return 4.0
    return min(7.0, max(3.5, height_pt * 0.28))

def _draw_paren(draw, ch, x_px, top_px, height_pt, width_pt):
    """Thin drawn parenthesis/bracket (a scaled glyph is far too bold)."""
    import math
    h, w = height_pt * 4, width_pt * 4
    if ch == '|':
        draw.line([(x_px + w / 2, top_px), (x_px + w / 2, top_px + h)],
                  fill='black', width=2)
        return
    if ch in '[]':
        edge = x_px + (2 if ch == '[' else w - 2)
        tick = x_px + (w - 2 if ch == '[' else 2)
        draw.line([(edge, top_px), (edge, top_px + h)], fill='black', width=2)
        draw.line([(edge, top_px), (tick, top_px)], fill='black', width=2)
        draw.line([(edge, top_px + h), (tick, top_px + h)], fill='black', width=2)
        return
    pts = []
    for i in range(33):
        t = i / 32
        bulge = math.sin(math.pi * t)
        if ch in '({⟨':
            x = x_px + w * (0.82 - 0.72 * bulge)
        else:
            x = x_px + w * (0.18 + 0.72 * bulge)
        pts.append((x, top_px + t * h))
    draw.line(pts, fill='black', width=2, joint='curve')

def _measure_box(s, base_pt):
    width = above = depth = 0.0
    for kind, val, exp in _box_items(s):
        if kind == 'text':
            segs = _limit_segments(val.replace('\x01', '∗'))
            w = _limit_width_pt(segs, base_pt)
            a = base_pt * (0.95 if any(lv == 1 for _, lv in segs) else 0.78)
            d = base_pt * (0.40 if any(lv == -1 for _, lv in segs) else 0.26)
            if not val.strip():
                a, d = base_pt * 0.5, base_pt * 0.2
        elif kind == 'frag':
            box = _FRAG_BOXES[val]
            w, a, d = box["width"], box["height"] - box["depth"], box["depth"]
        elif kind == 'paren':
            _o, inner, _c = val
            iw, ia, idp = _measure_box(inner, base_pt)
            pw = max(_paren_width_pt(_o, ia + idp + 2.4),
                     _paren_width_pt(_c, ia + idp + 2.4))
            w, a, d = iw + 2 * pw + 1.0, ia + 1.2, idp + 1.2
        else:  # sqrt
            iw, ia, idp = _measure_box(val, base_pt)
            w = (ia + idp + 2.6) * 0.62 + iw + 1.5
            a, d = ia + 2.6, idp
        if exp:
            es = _limit_segments(exp)
            w += _limit_width_pt(es, base_pt * 0.72) + 0.5
            a = max(a, a - 2.2 + base_pt * 0.72 * 0.95)
        width += w; above = max(above, a); depth = max(depth, d)
    return width, above, depth

def _draw_box(draw, img, s, x_px, baseline_px, base_pt):
    from PIL import Image as _Image
    x = x_px
    for kind, val, exp in _box_items(s):
        if kind == 'text':
            segs = _limit_segments(val.replace('\x01', '∗'))
            w_px = _draw_segments_at(draw, segs, x, baseline_px, base_pt)
            a = base_pt * (0.95 if any(lv == 1 for _, lv in segs) else 0.78)
        elif kind == 'frag':
            box = _FRAG_BOXES[val]
            frag_img = _Image.open(box["path"])
            top = baseline_px - (box["height"] - box["depth"]) * 4
            img.paste(frag_img, (round(x), round(top)))
            w_px, a = box["width"] * 4, box["height"] - box["depth"]
        elif kind == 'paren':
            o, inner, c = val
            iw, ia, idp = _measure_box(inner, base_pt)
            height_pt = ia + idp + 2.4
            pw = max(_paren_width_pt(o, height_pt),
                     _paren_width_pt(c, height_pt))
            top = baseline_px - (ia + 1.2) * 4
            for ch, gx in ((o, x), (c, x + (pw + iw + 1.0) * 4)):
                _draw_paren(draw, ch, gx, top, height_pt, pw)
            _draw_box(draw, img, inner, x + (pw + 0.5) * 4, baseline_px, base_pt)
            w_px, a = (iw + 2 * pw + 1.0) * 4, ia + 1.2
        else:  # sqrt
            iw, ia, idp = _measure_box(val, base_pt)
            height_pt = ia + idp + 2.6
            sqrt_w = height_pt * 0.62
            top = baseline_px - (ia + 2.6) * 4
            f = _pil_font(True, round(height_pt * 4 * 1.15))
            bb = f.getbbox('√')
            draw.text((x - bb[0], top - bb[1]), '√', font=f, fill='black')
            draw.line([(x + sqrt_w * 4 * 0.70, top + 1.5),
                       (x + (sqrt_w + iw + 1.5) * 4, top + 1.5)],
                      fill='black', width=2)
            _draw_box(draw, img, val, x + (sqrt_w + 1.0) * 4, baseline_px, base_pt)
            w_px, a = (sqrt_w + iw + 1.5) * 4, ia + 2.6
        x += w_px
        if exp:
            es = _limit_segments(exp)
            exp_baseline = baseline_px - (a - 2.2) * 4
            x += _draw_segments_at(draw, es, x + 2, exp_baseline,
                                   base_pt * 0.72) + 2
    return x - x_px

def _render_box(s, base_pt):
    import hashlib
    from PIL import Image, ImageDraw
    w, above, depth = _measure_box(s, base_pt)
    width_pt, height_pt = w + 1.6, above + depth
    key = hashlib.sha1(f"box|{_expand_key(s)}|{base_pt}".encode()).hexdigest()[:16]
    path = _FRAG_DIR / f"fracbox-{key}.png"
    if not path.exists():
        img = Image.new('RGB', (max(1, round(width_pt * 4)),
                                max(1, round(height_pt * 4))), 'white')
        d = ImageDraw.Draw(img)
        _draw_box(d, img, s, 0.8 * 4, above * 4, base_pt)
        img.save(path)
    return {"path": path, "width": width_pt, "height": height_pt, "depth": depth}

def _fraction_box(num, den, msize):
    import hashlib
    from PIL import Image, ImageDraw
    base_pt = 9.3 * (msize / 12.0)
    nw, na, nd = _measure_box(num, base_pt)
    dw, da, dd = _measure_box(den, base_pt)
    width_pt = max(nw, dw) + 7.0
    axis, gap = 2.5, 2.0
    above = axis + gap + nd + na
    depth = gap + da + dd - axis
    height_pt = above + depth
    key = hashlib.sha1(
        f"frac|{_expand_key(num)}|{_expand_key(den)}|{msize}".encode()
    ).hexdigest()[:16]
    path = _FRAG_DIR / f"frac-{key}.png"
    if not path.exists():
        img = Image.new('RGB', (max(1, round(width_pt * 4)),
                                max(1, round(height_pt * 4))), 'white')
        d = ImageDraw.Draw(img)
        baseline = above * 4
        bar_y = baseline - axis * 4
        d.line([(1.5 * 4, bar_y), ((width_pt - 1.5) * 4, bar_y)],
               fill='black', width=2)
        _draw_box(d, img, num, (width_pt - nw) * 4 / 2,
                  bar_y - gap * 4 - nd * 4, base_pt)
        _draw_box(d, img, den, (width_pt - dw) * 4 / 2,
                  bar_y + gap * 4 + da * 4, base_pt)
        img.save(path)
    return {"path": path, "width": width_pt, "height": height_pt, "depth": depth}

# --- Fraction span parsing (which text is numerator / denominator) ---
_TOKEN_RE = re.compile(
    r'(?P<frag>\x04\d+\x05)'
    r'|(?P<number>\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)'
    r'|(?P<word>[A-Za-z]+)'
    r'|(?P<script>[' + _SUB_CHARS + _SUP_CHARS + r']+)'
    r'|(?P<sym>[^\sA-Za-z0-9])')

def _tokenize(s):
    toks = []
    for m in _TOKEN_RE.finditer(s):
        kind = m.lastgroup
        text = m.group(0)
        if kind == 'sym' and toks and ord(text) in (0x302, 0x307):
            t0, s0, _e0, k0 = toks[-1]
            toks[-1] = (t0 + text, s0, m.end(), k0)
            continue
        toks.append((text, m.start(), m.end(), kind))
    return toks

_VARIABLE_WORDS = {"length", "width", "height", "area", "volume", "mass",
                   "time", "enc", "avg", "rms", "eff", "Area", "Length"}
_TEXT_2LETTER = {"is", "of", "to", "in", "on", "by", "at", "or", "an", "as",
                 "if", "it", "so", "no", "up", "us", "we", "he", "me", "my",
                 "do", "go", "am", "be", "a", "I"}

def _is_text_word(w, prose=False):
    if w in _FUNCTIONS or w in _GREEK or w in _VARIABLE_WORDS:
        return False
    if w in _TEXT_WORDS:
        return True
    if prose:
        if len(w) >= 3 and not w.isupper():
            return True
        if len(w) == 2 and w in _TEXT_2LETTER:
            return True
    if len(w) > 2 and w[0].isupper() and not w.isupper():
        return True
    return False

_OPENERS = {'(': ')', '[': ']', '{': '}', '⟨': '⟩'}

def _matching_token(toks, i):
    text = toks[i][0]
    if text == '|':
        for j in range(i + 1, len(toks)):
            if toks[j][0] == '|':
                return j
        return None
    if text not in _OPENERS:
        return None
    depth = 0
    for j in range(i, len(toks)):
        if toks[j][0] == text:
            depth += 1
        elif toks[j][0] == _OPENERS[text]:
            depth -= 1
            if depth == 0:
                return j
    return None

def _attachments_end(toks, i):
    while i < len(toks):
        text, _s, _e, kind = toks[i]
        if text in ('_', '^'):
            if i + 1 >= len(toks):
                return i
            if toks[i + 1][0] in _OPENERS or toks[i + 1][0] == '|':
                j = _matching_token(toks, i + 1)
                if j is None:
                    return i
                i = j + 1
            else:
                i += 2
            continue
        if kind == 'script' or text in ('′', '″', '!', '°'):
            i += 1; continue
        break
    return i

def _factor_end(toks, i, allow_operator=False, prose=False):
    if i >= len(toks):
        return None
    text, _s, _e, kind = toks[i]
    if kind in ('frag', 'number'):
        return _attachments_end(toks, i + 1)
    if kind == 'word':
        if text == 'lim' or _is_text_word(text, prose):
            return None
        if text in _FUNCTIONS:
            j = _attachments_end(toks, i + 1)
            if j < len(toks) and (toks[j][0] in _OPENERS or toks[j][0] == '|'):
                k = _matching_token(toks, j)
                return _attachments_end(toks, k + 1) if k is not None else j
            if j < len(toks):
                arg = _factor_end(toks, j, prose=prose)
                if arg is not None:
                    return arg
            return j
        return _attachments_end(toks, i + 1)
    if text == '√':
        if i + 1 < len(toks) and (toks[i + 1][0] in _OPENERS
                                  or toks[i + 1][0] == '|'):
            k = _matching_token(toks, i + 1)
            return _attachments_end(toks, k + 1) if k is not None else i + 1
        arg = _factor_end(toks, i + 1, prose=prose)
        return arg if arg is not None else i + 1
    if text in '∫ΣΠ':
        if not allow_operator:
            return None
        j = _attachments_end(toks, i + 1)
        while j < len(toks):
            if toks[j][0] in ('×', '·', '*'):
                j += 1; continue
            if prose and toks[j][0] == '(':
                k = _matching_token(toks, j)
                if k is not None and any(
                        t[0] == '=' or (t[3] == 'word' and _is_text_word(t[0], prose))
                        for t in toks[j:k + 1]):
                    break
            fe = _factor_end(toks, j, prose=prose)
            if fe is None:
                break
            j = fe
        return j
    if text in _OPENERS or text == '|':
        k = _matching_token(toks, i)
        return _attachments_end(toks, k + 1) if k is not None else None
    if kind == 'sym' and text not in '+-−=<>≤≥≈≡∝→⇒,;:±∓/×·*()[]{}⟨⟩|.?!~"“”':
        return _attachments_end(toks, i + 1)
    return None

def _denominator_end(toks, i, prose=False):
    if i < len(toks) and toks[i][0] in ('−', '-', '+'):
        i += 1
    if i >= len(toks):
        return None
    first = toks[i][0]
    j = _factor_end(toks, i, allow_operator=True, prose=prose)
    if j is None:
        return None
    if first in '∫ΣΠ' or first in _OPENERS or first == '|' or toks[i][3] == 'frag':
        return j
    while j < len(toks):
        text, _s, _e, kind = toks[j]
        if text in _OPENERS or text == '|' or kind == 'number':
            break
        if text in '∫ΣΠ' or text == 'lim':
            break
        fe = _factor_end(toks, j, prose=prose)
        if fe is None or fe == j:
            break
        j = fe
    return j

_STOP_OPS = {'+', '−', '-', '=', '<', '>', '≤', '≥', '≈', '≡', '∝', '→',
             '⇒', ',', ';', ':', '±', '∓'}

def _numerator_start(toks, slash_i, den_first, prose=False):
    pipes_before = sum(1 for t in toks[:slash_i] if t[0] == '|')
    depth = pipe_depth = 0
    start = slash_i
    i = slash_i - 1
    while i >= 0:
        text, _s, _e, kind = toks[i]
        prev_script = i > 0 and toks[i - 1][0] in ('_', '^')
        if depth == 0 and pipe_depth == 0 and not prev_script:
            if text in _STOP_OPS or text == '/':
                break
            if prose and text in ('*', '~', '.', '?', '!', '"', '“', '”', '—', '–'):
                break
            if text in '∫ΣΠ' and den_first not in '∫ΣΠ':
                start = _attachments_end(toks, i + 1)
                break
            if kind == 'word' and (text == 'lim' or _is_text_word(text, prose)):
                break
            if text in _OPENERS:
                break
            if text == '|' and pipes_before % 2 == 1:
                break
        if text in (')', ']', '}', '⟩'):
            depth += 1
        elif text in _OPENERS:
            if depth > 0:
                depth -= 1
            else:
                break
        elif text == '|':
            pipe_depth = 1 - pipe_depth
        start = i
        i -= 1
    return start

def _strip_outer_group(s):
    s = s.strip()
    while len(s) >= 2 and s[0] in '([{' and _matching_close(s, 0) == len(s) - 1:
        s = s[1:-1].strip()
    return s

def _is_unit_slash(num, den, prose=False):
    if prose:
        _u = r'(?:kg|mol|Hz|Pa|dB|eV|cm|mm|km|rad|min|m|s|N|J|W|K|A|V|C|Ω|T|H|F|g|L|h)'
        if re.fullmatch(_u + r'(?:[²³])?(?:·' + _u + r'(?:[²³])?)?', num.strip()) \
                and re.fullmatch(_u + r'(?:[²³])?', den.strip()):
            return True
    den_first = re.match(r'[A-Za-zΩ]+', den.strip())
    if not den_first or den_first.group(0) not in _UNITS:
        return False
    den_unit = den.strip()
    if re.search(r'\d', num) and den_unit in ('s', 's²', 'm²', 'm³', 'C²', 'kg', 'K') \
            and re.search(r'[\s·](?:kg|mol|Hz|Pa|dB|eV|cm|mm|km|m|s|N|J|W|K|A|V|C|Ω|T|H|F|g|L)'
                          r'(?:[²³])?$', num.strip()):
        return True
    if re.search(r'\d[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]*\s+(?:kg|mol|Hz|Pa|dB|eV|cm|mm|km|m|s|N|J|W|K|A|V|C|Ω|T|H|F|g|L)'
                 r'(?:[²³])?$', num.strip()):
        return True
    return False

def _wrap_fraction_groups(s, msize):
    """Tall parens/brackets/bars and sqrt around groups holding a fraction."""
    base_pt = 10.0 * (msize / 12.0)
    for _ in range(60):
        best = None
        for i, ch in enumerate(s):
            start = i
            if ch == '√' and i + 1 < len(s) and s[i + 1] == '(':
                j = _matching_close(s, i + 1)
                if j is None or not _PLACEHOLDER_RE.search(s[i + 2:j]):
                    continue
                end = j + 1
            elif ch in '([{⟨|':
                if i > 0 and s[i - 1] in '^_√':
                    continue  # sqrt group is wrapped whole, with vinculum
                j = _matching_close(s, i)
                if j is None or not _PLACEHOLDER_RE.search(s[i + 1:j]):
                    continue
                _exp, end = _trailing_exponent(s, j + 1)
            else:
                continue
            if best is None or (end - start) < (best[1] - best[0]):
                best = (start, end)
        if best is None:
            break
        start, end = best
        placeholder = _register_box(_render_box(s[start:end], base_pt))
        s = s[:start] + placeholder + s[end:]
    return s

def _extract_fractions(s, msize, prose=False):
    """Replace divisions with stacked-fraction placeholders.

    prose=True (tall inline blocks) bounds spans at English words,
    sentence punctuation and markdown emphasis, and keeps unit ratios
    in slash form.
    """
    import os
    # Protect slashes inside exponents/subscripts: x^(1/2), a_{1/2} stay inline.
    chars = list(s)
    for m in re.finditer(r'[\^_]([({])', s):
        j = _matching_close(s, m.start(1))
        if j is not None:
            for k in range(m.start(1), j):
                if chars[k] == '/':
                    chars[k] = '\x06'
    s = ''.join(chars)
    for _ in range(80):
        # Innermost slash first, then leftmost (a/b/c associates left).
        candidates = []
        depth = 0
        for i, ch in enumerate(s):
            if ch in '([{⟨':
                depth += 1
            elif ch in ')]}⟩':
                depth -= 1
            elif ch == '/':
                candidates.append((depth, i))
        if not candidates:
            break
        _depth, slash = min(candidates)
        toks = _tokenize(s)
        slash_i = next(i for i, t in enumerate(toks) if t[1] == slash)
        den_end = _denominator_end(toks, slash_i + 1, prose)
        if den_end is None or den_end <= slash_i + 1:
            s = s[:slash] + '\x06' + s[slash + 1:]; continue
        den_first = toks[slash_i + 1][0]
        if den_first in ('−', '-', '+') and slash_i + 2 < len(toks):
            den_first = toks[slash_i + 2][0]
        num_start = _numerator_start(toks, slash_i, den_first, prose)
        if num_start >= slash_i:
            s = s[:slash] + '\x06' + s[slash + 1:]; continue
        # A derivative fraction keeps only the derivative in the numerator:
        # μΔx ∂²y/∂t² is μΔx times the derivative, not (μΔx ∂²y)/∂t².
        den_text = s[toks[slash_i + 1][1]:toks[den_end - 1][2]]
        if re.match(r'\s*(?:∂|d[A-Za-zα-ω])', den_text):
            for k in range(slash_i - 1, num_start - 1, -1):
                if toks[k][0] == '∂' or (toks[k][0] == 'd' and k + 1 < slash_i
                                         and toks[k + 1][3] in ('word', 'sym', 'script')):
                    # d²u/dr²: the d carries its own superscript
                    if k > num_start and toks[k - 1][0] not in ('×', '·', '*'):
                        num_start = k
                    elif k > num_start:
                        num_start = k
                    break
        # A parenthesised prefactor before × stays outside the fraction:
        # (μ₀/4π) × I ds sin θ / r², not ((μ₀/4π) × I ds sin θ)/r².
        depth = 0
        for k in range(num_start, slash_i):
            if toks[k][0] in _OPENERS:
                depth += 1
            elif toks[k][0] in (')', ']', '}', '⟩'):
                depth -= 1
            elif depth == 0 and toks[k][0] in ('×', '·') and k > num_start:
                before = toks[k - 1]
                if before[3] in ('frag', 'script') or before[0] in (')', ']', '}'):
                    num_start = k + 1
        num = s[toks[num_start][1]:toks[slash_i - 1][2]]
        den = den_text
        if _is_unit_slash(num, den, prose):
            s = s[:slash] + '\x06' + s[slash + 1:]; continue
        num_clean = _extract_fractions(_strip_outer_group(num), msize, prose)
        den_clean = _extract_fractions(_strip_outer_group(den), msize, prose)
        if not num_clean or not den_clean:
            s = s[:slash] + '\x06' + s[slash + 1:]; continue
        if os.environ.get('FRACTION_DEBUG'):
            print(f"FRAC [{num_clean}] / [{den_clean}]   in: {s}")
        placeholder = _register_box(_fraction_box(num_clean, den_clean, msize))
        s = s[:toks[num_start][1]] + placeholder + s[toks[den_end - 1][2]:]
    s = _wrap_fraction_groups(s, msize)
    return s.replace('\x06', '/')


def _math_segment(s, msize, display=False):
    s = _latex(s)
    # spelled-out Greek / sum / int as base of a subscript: theta_s, sum_i, m_alpha
    s = re.sub(r'\b(' + '|'.join(_GREEK) + r')(?=_)', lambda m: _GREEK[m.group(1)], s)
    s = re.sub(r'\bsum(?=_)', 'Σ', s)
    s = re.sub(r'\bint(?=_)', '∫', s)
    s = re.sub(r'_(' + '|'.join(_GREEK) + r')\b', lambda m: '_' + _GREEK[m.group(1)], s)
    s = re.sub(r'<([A-Za-z])>', r'⟨\1⟩', s)  # <A> average notation
    s = re.sub(r'\bx\*', 'x\x01', s)  # x* fixed point, not italic markup
    s = re.sub(r'_<([A-Za-z]+)>', r'_{⟨\1⟩}', s)  # Σ_<ij> neighbour sum
    # A block with display-style limits already has tall lines, so stacked
    # fractions there cost no extra height (user, 2026-12-11).
    _tall = any(ch in s for ch in '∫ΣΠ')
    if display:
        s = re.sub(r'\b(' + '|'.join(_GREEK) + r')\b',
                   lambda m: _GREEK[m.group(1)], s)
    if display or _tall:
        s = re.sub(r'\bsqrt\(', '√(', s)
        s = _extract_fractions(s, msize, prose=not display)  # stacked fractions
    s, _frags = _extract_limits(s, msize)  # display-style limits above/below
    s = html.escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<i>\1</i>', s)
    s = _scripts(s)
    s = s.replace('x\x01', 'x<super>*</super>')
    # math symbols in Noto Sans Math, slightly larger than body
    # (smaller inside sub/superscripts)
    parts = re.split(r'(<sub>.*?</sub>|<super>.*?</super>)', s)
    out = []
    for part in parts:
        size = msize - 4 if part.startswith(('<sub>', '<super>')) else msize
        out.append(re.sub('([' + MATH_SYMBOLS + '])',
                   lambda m: f'<font face="{MATH_FONT}" size="{size}">{m.group(1)}</font>', part))
    s = ''.join(out)
    for _i, _frag in enumerate(_frags):
        s = s.replace(f'\x02{_i}\x03', _frag)
    s = _PLACEHOLDER_RE.sub(
        lambda m: '<img src="{path}" width="{width:.2f}" height="{height:.2f}" '
                  'valign="{valign:.2f}"/>'.format(
                      valign=-_FRAG_BOXES[int(m.group(1))]["depth"],
                      **_FRAG_BOXES[int(m.group(1))]), s)
    return s

def inline(s, msize=12, display=False):
    parts = re.split(r'(`[^`]+?`)', s)
    out = []
    for part in parts:
        if len(part) >= 2 and part.startswith('`') and part.endswith('`'):
            out.append('<font face="DejaVuSansMono" size="8.5">'
                       + html.escape(part[1:-1]) + '</font>')
        else:
            out.append(_math_segment(part, msize, display=display))
    return ''.join(out)

def _para(markup, style, bulletText=None):
    """Paragraph, with leading grown when it contains a stacked-limit fragment
    (display-style limits are taller than one text line; without this the
    fragment would overlap the lines above/below)."""
    if '<img' in markup:
        _lead = 24 if style.name.startswith('cell') else max(style.leading, 21.5)
        _before, _after = 9, 7
        if style.name == 'eq':  # stacked fractions are taller than limit stacks
            _lead, _before, _after = 25, 5, 5
        _heights = [float(h) for h in re.findall(r'height="([0-9.]+)"', markup)]
        if _heights:
            _lead = max(_lead, max(_heights) + 5)
            _extra = max(0.0, (max(_heights) - 22) / 2)
            _before, _after = _before + _extra, _after + _extra
        style = ParagraphStyle(style.name + '-lim', parent=style,
                               leading=_lead,
                               spaceBefore=style.spaceBefore + _before,
                               spaceAfter=style.spaceAfter + _after)
    if bulletText is None:
        return Paragraph(markup, style)
    return Paragraph(markup, style, bulletText=bulletText)

def md_to_flow(text):
    flow, lines, i = [], text.splitlines(), 0
    para = []
    def flush():
        if para:
            flow.append(_para(inline(' '.join(para)), body)); para.clear()
    while i < len(lines):
        ln = lines[i].rstrip()
        if ln.startswith('|') and i+1 < len(lines) and re.match(r'^\|[\s:\-|]+\|$', lines[i+1].strip()):
            flush()
            rows, _has_frag = [], False
            header = [c.strip().replace('\x00','|') for c in ln.strip().strip('|').replace(r'\|','\x00').split('|')]
            _hm = [inline(c, 10.5) for c in header]
            _has_frag = _has_frag or any('<img' in m for m in _hm)
            rows.append([_para(m, cellh) for m in _hm])
            i += 2
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [c.strip().replace('\x00','|') for c in lines[i].strip().strip('|').replace(r'\|','\x00').split('|')]
                _cm = [inline(c, 10.5) for c in cells]
                _has_frag = _has_frag or any('<img' in m for m in _cm)
                rows.append([_para(m, cell) for m in _cm]); i += 1
            n = len(header)
            t = Table(rows, colWidths=[COLW/n]*n, repeatRows=1)
            _pad = (9, 10) if _has_frag else (2.5, 2.5)
            t.setStyle(TableStyle([
                ('GRID', (0,0), (-1,-1), 0.4, colors.black),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 3), ('RIGHTPADDING', (0,0), (-1,-1), 3),
                ('TOPPADDING', (0,0), (-1,-1), _pad[0]),
                ('BOTTOMPADDING', (0,0), (-1,-1), _pad[1]),
            ]))
            flow += [Spacer(1,3), t, Spacer(1,6)]
            continue
        if not ln.strip():
            flush(); i += 1; continue
        if ln.startswith('# '):
            flush(); flow.append(_para(inline(ln[2:].strip(), 13.5), h1)); i += 1; continue
        if ln.startswith('## '):
            flush(); flow.append(_para(inline(ln[3:].strip(), 13.5), h1)); i += 1; continue
        if ln.startswith('### '):
            flush(); flow.append(_para(inline(ln[4:].strip()), h2)); i += 1; continue
        if ln.strip() == '---':
            flush(); flow.append(HRFlowable(width='100%', thickness=0.4, color=colors.black,
                                            spaceBefore=4, spaceAfter=6)); i += 1; continue
        if ln.strip().startswith('$$') and ln.strip().endswith('$$') and len(ln.strip()) > 4:
            flush(); flow.append(_para(inline(ln.strip()[2:-2].strip(), display=True), eq)); i += 1; continue
        if ln.startswith('> '):
            flush(); flow.append(_para(inline(ln[2:].strip()),
                                 ParagraphStyle('q', parent=body, leftIndent=10, borderPadding=(0,0,0),
                                                alignment=TA_LEFT))); i += 1; continue
        m = re.match(r'^[-*] (.*)', ln)
        if m:
            flush(); flow.append(_para(inline(m.group(1)), bullet, bulletText='•')); i += 1; continue
        m = re.match(r'^(\d+)\. (.*)', ln)
        if m:
            flush(); flow.append(_para(inline(m.group(2)), bullet, bulletText=m.group(1)+'.')); i += 1; continue
        para.append(ln.strip()); i += 1
    flush()
    return flow

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('DejaVuSans', 7)
    canvas.drawString(MARGIN, H-10*mm, f"{LABEL}  {TITLE}")
    canvas.drawRightString(W-MARGIN, H-10*mm, "Personalized Textbooks")
    canvas.setLineWidth(0.4); canvas.line(MARGIN, H-11.5*mm, W-MARGIN, H-11.5*mm)
    canvas.line(MARGIN, 11.5*mm, W-MARGIN, 11.5*mm)
    canvas.setFont('DejaVuSansMono', 6.5)
    canvas.drawString(MARGIN, 8*mm, UUID)
    canvas.setFont('DejaVuSans', 7)
    canvas.drawRightString(W-MARGIN, 8*mm, f"Page {doc.page}")
    canvas.restoreState()

doc = BaseDocTemplate(str(OUT), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                      topMargin=16*mm, bottomMargin=14*mm,
                      title=f"{LABEL} {TITLE}", author="Personalized Textbooks")
frames = [Frame(MARGIN, BOTH, COLW, COLH, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
          Frame(MARGIN+COLW+GUTTER, BOTH, COLW, COLH, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)]
doc.addPageTemplates([PageTemplate(id='two', frames=frames, onPage=header_footer)])

story = []
# Cover (flows in two columns like the rest)
story.append(Paragraph("Personalized Textbooks", cover_t))
story.append(Paragraph(f"{LABEL}", h1))
story.append(Paragraph(TITLE, h1))
story.append(Paragraph(f"Physics knowledge graph, node <b>{NODE_ID}</b>. "
                       "One sprint, about two weeks. This single file contains all topics, "
                       "exercises, and the final evaluation.", body))
story.append(Paragraph("Sprint ID (UUID):", h2))
story.append(Paragraph(UUID, mono))
story.append(Image(str(QR_PNG), width=38*mm, height=38*mm))
story.append(Paragraph("Scan the QR code to copy the sprint UUID. When you submit the "
                       "evaluation, send Muse that UUID with your answers. Do not type it by hand.", small))
story.append(Spacer(1,6))
story.append(Paragraph("How to use this sprint", h1))
for t in [
    "Work topic by topic, in order. Each topic fits one sitting. Interruptions are expected; the topic boundary is the restart point.",
    "Read with paper and pencil. Redo every worked example yourself before reading its solution line. Reading a solution is not the same skill as producing one.",
    "Do the calculation exercises before looking at the solutions at the end of the topic. A wrong answer is data: find the exact step where it broke.",
    "Write the essay answers in your own words. Short is fine. Vague is not. If you cannot explain it without the book's phrases, you do not own it yet.",
    "The evaluation at the end has no solutions in this file. It is the only part fed back into the system. Its result adapts the next sprint. It is a measurement, not a verdict.",
    "If a topic is already easy, do its exercises. If they are also easy, move on. Do not reread what you can already do.",
]:
    story.append(Paragraph(t, bullet, bulletText='•'))
story.append(Paragraph("Contents", h1))
def _topic_key(p):
    if p.name.startswith('99p-'):
        return 99.5
    return int(p.name.split('-')[0]) if p.name.split('-')[0].isdigit() else 999
_topic_files = sorted((SPRINT/'topics').glob('*.md'), key=_topic_key)
_contents = []
for _p in _topic_files:
    _h = next((ln[2:].strip() for ln in _p.read_text().splitlines() if ln.startswith('# ')), _p.stem)
    if _p.name.startswith('99p-'):
        _contents.append(("P.", _h))
    elif _p.name.startswith('99-'):
        _contents.append(("E.", _h))
    elif _p.name.startswith('100-'):
        _contents.append(("A.", "Appendix: How each topic is used in engineering (curiosity reading, not evaluated)"))
    else:
        _contents.append((f"{len(_contents)+1}.", _h))
for _num, _t in _contents:
    story.append(Paragraph(inline(_t), bullet, bulletText=_num))
story.append(PageBreak())

topics = sorted((SPRINT/'topics').glob('*.md'), key=_topic_key)
for idx, p in enumerate(topics):
    if p.name.startswith('100-') or p.name.startswith('99p-'):
        story.append(PageBreak())
        story += md_to_flow(p.read_text())
        continue
    if p.name.startswith('99-'):
        story.append(PageBreak())
        lines = p.read_text().splitlines()
        story += md_to_flow(lines[0])
        story.append(Paragraph(UUID, mono))
        story.append(Image(str(QR_PNG), width=38*mm, height=38*mm))
        story.append(Paragraph("Scan to copy the sprint UUID. Submit this evaluation by sending "
                               "Muse that UUID with your answers.", small))
        story.append(Spacer(1,6))
        story += md_to_flow('\n'.join(lines[1:]))
        continue
    if idx > 0:
        story.append(FrameBreak())
    story += md_to_flow(p.read_text())

doc.build(story)
print(f"Built {OUT}")
