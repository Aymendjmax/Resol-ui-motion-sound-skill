#!/usr/bin/env python3
"""Regenerate the Resolui brand assets (SVG with outlined text + PNG renders) -> assets/brand/.
Mark = the "Re · Sol · Do" direction: two hollow notes (Re, Sol) waiting, one solid note (Do) that has settled.
Font: Google Sans (SIL OFL) - pass --font path/to/GoogleSans[GRAD,opsz,wght].ttf  (text is converted to paths,
so the finished SVGs need no font at view time).
   pip install fonttools uharfbuzz resvg-py
   python tools/build_brand_assets.py --font GoogleSans.ttf --out assets/brand"""
import argparse, io, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb
import resvg_py

THEMES = {  # ink, tone, sol, bg, muted, line
    "light": dict(ink="#1F1B33", tone="#A9A6B2", sol="#D26C14", bg="#F2EFF5", muted="#5A566B", line="#1F1B3324"),
    "dark":  dict(ink="#F2EFF5", tone="#5E5B6D", sol="#F2A33A", bg="#1F1B33", muted="#B3AFC4", line="#F2EFF529"),
}


def instance(path, wght):
    return instancer.instantiateVariableFont(TTFont(path), {"wght": wght, "opsz": 18, "GRAD": 0}, inplace=False)


def text_path(font, text, size, x, y, spacing=0.0):
    buf = io.BytesIO(); font.save(buf)
    hbfont = hb.Font(hb.Face(buf.getvalue()))
    b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(hbfont, b, {"kern": True})
    sc = size / font["head"].unitsPerEm; gs = font.getGlyphSet(); order = font.getGlyphOrder(); cx = x; d = []
    for info, pos in zip(b.glyph_infos, b.glyph_positions):
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        gs[order[info.codepoint]].draw(TransformPen(pen, (sc, 0, 0, -sc, cx + pos.x_offset * sc, y - pos.y_offset * sc)))
        d.append(pen.getCommands()); cx += pos.x_advance * sc + spacing
    return " ".join(d), cx


def mark(t, uid):
    c = THEMES[t]
    return (f'<g transform="translate(-9 -10)"><defs><mask id="m{uid}" maskUnits="userSpaceOnUse" x="-30" y="-30" width="260" height="260">'
            f'<rect x="-30" y="-30" width="260" height="260" fill="#fff"/><circle cx="46" cy="112" r="22" fill="#000"/>'
            f'<circle cx="100" cy="56" r="22" fill="#000"/></mask></defs>'
            f'<path d="M46 112C58 70 76 56 100 56C130 56 152 96 154 146" fill="none" stroke="{c["ink"]}" stroke-width="6" stroke-linecap="round" mask="url(#m{uid})"/>'
            f'<circle cx="46" cy="112" r="15" fill="none" stroke="{c["ink"]}" stroke-width="8"/>'
            f'<circle cx="100" cy="56" r="15" fill="none" stroke="{c["ink"]}" stroke-width="8"/>'
            f'<circle cx="154" cy="146" r="37" fill="none" stroke="{c["tone"]}" stroke-width="4"/>'
            f'<circle cx="154" cy="146" r="23" fill="{c["sol"]}"/></g>')


def png(svg, path, width=None, bg=None):
    kw = {"svg_string": svg}
    if width: kw["width"] = width
    if bg: kw["background"] = bg
    open(path, "wb").write(resvg_py.svg_to_bytes(**kw))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--font", required=True); ap.add_argument("--out", default="assets/brand")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    f600, f400 = instance(a.font, 600), instance(a.font, 400)
    d1, x1 = text_path(f600, "Resol", 88, 176, 102, -2); d2, x2 = text_path(f400, "ui", 88, x1, 102, -2)
    W = round(x2 + 16); words = (d1, d2)

    def lockup_body(t, uid):
        c = THEMES[t]
        return (f'<g transform="scale(.75)">{mark(t, uid)}</g><path d="{words[0]}" fill="{c["ink"]}"/><path d="{words[1]}" fill="{c["ink"]}"/>')

    def lockup(t, bg=False):
        c = THEMES[t]
        rect = f'<rect width="{W}" height="150" fill="{c["bg"]}"/>' if bg else ""
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 150" role="img" aria-label="Resolui">{rect}{lockup_body(t, "L" + t)}</svg>'

    def icon(t):
        c = THEMES[t]
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="Resolui app icon">'
                f'<rect x="1" y="1" width="198" height="198" rx="46" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
                f'<g transform="translate(34 34) scale(.66)">{mark(t, "I" + t)}</g></svg>')

    def markonly(t):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="Resolui mark">{mark(t, "M" + t)}</svg>'

    for t in THEMES:
        for name, svg, w in [(f"resolui-logo-{t}", lockup(t), 1600), (f"resolui-mark-{t}", markonly(t), 512), (f"resolui-icon-{t}", icon(t), 512)]:
            open(os.path.join(a.out, name + ".svg"), "w").write(svg); png(svg, os.path.join(a.out, name + ".png"), w)
        png(lockup(t, bg=True), os.path.join(a.out, f"resolui-logo-{t}-on-{t}.png"), 1600)

    # social preview 1280x640 (dark)
    c = THEMES["dark"]; s = 1.85; lw = W * s; ox = (1280 - lw) / 2
    tag, tx = text_path(f400, "Soft, frame-synced sound design for any silent video.", 34, 0, 0, 0)
    tag2, tx2 = text_path(f400, "An AI skill  ·  synthesized audio  ·  no samples, no licensing", 24, 0, 0, 0)
    soc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640"><rect width="1280" height="640" fill="{c["bg"]}"/>'
           f'<g transform="translate({ox:.1f} 105) scale({s})">{lockup_body("dark", "S")}</g>'
           f'<g transform="translate({(1280 - tx) / 2:.1f} 430)"><path d="{tag}" fill="{c["ink"]}"/></g>'
           f'<g transform="translate({(1280 - tx2) / 2:.1f} 492)"><path d="{tag2}" fill="{c["muted"]}"/></g>'
           f'<circle cx="640" cy="580" r="7" fill="{c["sol"]}"/></svg>')
    open(os.path.join(a.out, "social-preview.svg"), "w").write(soc); png(soc, os.path.join(a.out, "social-preview.png"), 1280)

    # brand sheet: both backgrounds + palette
    sw = [("Dusk", "#1F1B33", "#F2EFF5"), ("Haze", "#F2EFF5", "#1F1B33"), ("Sol (light)", "#D26C14", "#F2EFF5"), ("Sol (dark)", "#F2A33A", "#1F1B33")]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 840"><rect width="1600" height="840" fill="#FFFFFF"/>']
    for i, t in enumerate(["light", "dark"]):
        x = 40 + i * 780
        parts.append(f'<rect x="{x}" y="40" width="740" height="420" rx="28" fill="{THEMES[t]["bg"]}" stroke="#1F1B3322"/>'
                     f'<g transform="translate({x + 34} 158) scale(1.22)">{lockup_body(t, "B" + t)}</g>')
    for i, (n, hexv, fg) in enumerate(sw):
        x = 40 + i * 390
        lab, _ = text_path(f600, n, 30, x + 24, 560 + 56, 0); code, _ = text_path(f400, hexv, 24, x + 24, 560 + 96, 0)
        parts.append(f'<rect x="{x}" y="500" width="370" height="170" rx="22" fill="{hexv}" stroke="#1F1B3322"/>'
                     f'<path d="{lab}" fill="{fg}"/><path d="{code}" fill="{fg}" opacity=".85"/>')
    ic = lambda t, x: f'<g transform="translate({x} 710) scale(.9)">{icon(t).split("role=")[1].split(">", 1)[1].rsplit("</svg>", 1)[0]}</g>'
    parts.append(ic("dark", 40) + ic("light", 240) + "</svg>")
    sheet = "".join(parts); open(os.path.join(a.out, "brand-sheet.svg"), "w").write(sheet); png(sheet, os.path.join(a.out, "brand-sheet.png"), 1600)
    print("assets ->", a.out, sorted(os.listdir(a.out)))


if __name__ == "__main__":
    main()
