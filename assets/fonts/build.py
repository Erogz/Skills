"""Rebuild the embedded Inter subset in every SVG under assets/.

The SVGs are loaded through <img> on GitHub, where page fonts and network
requests are unavailable. Inter is therefore embedded as a base64 WOFF2 subset
inside each file.

Usage:
    python assets/fonts/build.py <path to InterVariable.woff2>

Download the source font once from https://rsms.me/inter/font-files/ and run
this script again whenever an SVG gains text. License: assets/fonts/OFL.txt.
"""

import base64
import io
import pathlib
import re
import sys

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ASSETS = pathlib.Path(__file__).resolve().parent.parent
FAMILY = "Inter,'Segoe UI',system-ui,-apple-system,sans-serif"
NOTE = ("<!-- Typeface: Inter by Rasmus Andersson, SIL Open Font License 1.1. "
        "Subset embedded as WOFF2, see assets/fonts/OFL.txt -->")

# printable ASCII, Latin-1, Latin Extended-A, quotes and dashes, arrows, blocks
RANGES = [(0x20, 0x7E), (0xA0, 0xFF), (0x100, 0x17F), (0x2010, 0x2027),
          (0x2190, 0x21FF), (0x2580, 0x259F), (0x25A0, 0x25FF)]

SVGS = sorted(ASSETS.glob("*.svg"))


def charset() -> str:
    chars = set()
    for svg in SVGS:
        for chunk in re.findall(r">([^<>]+)<", svg.read_text(encoding="utf-8")):
            chars.update(chunk)
    for low, high in RANGES:
        chars.update(chr(c) for c in range(low, high + 1))
    return "".join(sorted(c for c in chars if c.isprintable()))


def build(source: pathlib.Path) -> str:
    font = TTFont(source, recalcTimestamp=False)
    font.recalcTimestamp = False
    instancer.instantiateVariableFont(font, {"wght": (400, 700), "opsz": 16}, inplace=True)

    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["kern", "liga", "calt"]
    options.name_IDs = [1, 2]
    options.hinting = False

    options.drop_tables += ["DSIG"]
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(text=charset())
    subsetter.subset(font)

    buffer = io.BytesIO()
    subset.save_font(font, buffer, options)
    data = buffer.getvalue()
    cache = ASSETS / "fonts" / ".subset.woff2"
    if not cache.exists() or cache.read_bytes() != data:
        cache.write_bytes(data)
    return base64.b64encode(data).decode()


def inject(svg: pathlib.Path, payload: str) -> None:
    css = ("<style>@font-face{font-family:'Inter';font-style:normal;"
           f"font-weight:400 700;src:url(data:font/woff2;base64,{payload}) "
           "format('woff2')}</style>")
    raw = svg.read_bytes().decode("utf-8")
    eol = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    if "<style>@font-face" in text:
        text = re.sub(r"<style>@font-face.*?</style>", css, text, count=1, flags=re.S)
    elif "<defs>" in text:
        text = text.replace("<defs>", "<defs>" + css, 1)
        text = re.sub(r"(<svg[^>]*>)", r"\1\n  " + NOTE, text, count=1)
    # Only prepend Inter to stacks that do not already lead with it, so repeat
    # runs stay byte identical instead of stacking "Inter,Inter,...".
    text = re.sub(r"(?<!Inter,)'Segoe UI',system-ui,-apple-system,sans-serif", FAMILY, text)
    payload_bytes = text.replace("\n", eol).encode("utf-8")
    if payload_bytes != raw.encode("utf-8"):
        svg.write_bytes(payload_bytes)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[0])
        return 1
    source = pathlib.Path(sys.argv[1])
    payload = build(source)
    for svg in SVGS:
        inject(svg, payload)
        print(f"{svg.name}: {svg.stat().st_size / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
