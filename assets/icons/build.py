"""Build the 24px icon tiles used in README.md.

Every icon is drawn by hand inside a 24x24 box: a dark rounded tile from the
repo palette plus one accent stroke glyph. Glyphs share one grammar, 1.7px
stroke, round caps and joins, and stay inside the 6 to 18 safe area.

Usage:
    python assets/icons/build.py
"""

import pathlib
from textwrap import dedent

OUT = pathlib.Path(__file__).resolve().parent

PALETTE = {
    "ground": "#0b1220",
    "ink": "#f8fafc",
    "cyan": "#22d3ee",
    "blue": "#38bdf8",
    "amber": "#f59e0b",
    "violet": "#a78bfa",
    "rose": "#fb7185",
    "lime": "#a3e635",
}

# name: (palette key, glyph markup). {a} is the resolved accent color.
ICONS = {
    "download": ("cyan", """
      <path d="M12 6.5v7.6m0 0 3.1-3.1M12 14.1 8.9 11M6.5 17.5h11"/>
    """),
    "grid": ("blue", """
      <rect x="6" y="6" width="5.2" height="5.2" rx="1.3"/>
      <rect x="12.8" y="6" width="5.2" height="5.2" rx="1.3"/>
      <rect x="6" y="12.8" width="5.2" height="5.2" rx="1.3"/>
      <rect x="12.8" y="12.8" width="5.2" height="5.2" rx="1.3"/>
    """),
    "search": ("cyan", """
      <circle cx="10.8" cy="10.8" r="4.5"/>
      <path d="m14.2 14.2 3.3 3.3"/>
    """),
    "a11y": ("blue", """
      <circle cx="12" cy="6.7" r="1.65"/>
      <path d="M6.6 10.1c3.5 1 7.3 1 10.8 0M12 10.1v3.6M9.4 17.4 12 13.7l2.6 3.7"/>
    """),
    "gauge": ("amber", """
      <path d="M5.6 15.2a6.4 6.4 0 1 1 12.8 0"/>
      <path d="m12 15.2 3.2-4.1"/>
      <circle cx="12" cy="15.2" r="1.15" fill="{a}" stroke="none"/>
    """),
    "type": ("violet", """
      <path d="M6.5 8.2V6.5h11v1.7M12 6.5v11M9.4 17.5h5.2"/>
    """),
    "shield": ("rose", """
      <path d="M12 5.3 16.9 7.4v3.9c0 3.2-2 5.6-4.9 6.7-2.9-1.1-4.9-3.5-4.9-6.7V7.4z"/>
      <path d="m9.6 11.6 1.7 1.7 3-3.2"/>
    """),
    "chat": ("amber", """
      <path d="M6 8.3A2.3 2.3 0 0 1 8.3 6h7.4A2.3 2.3 0 0 1 18 8.3v4.9a2.3 2.3 0 0 1-2.3 2.3h-3.1L9.4 18v-2.5H8.3A2.3 2.3 0 0 1 6 13.2z"/>
      <path d="M9.4 9.5h5.2M9.4 12h3.1"/>
    """),
    "target": ("violet", """
      <circle cx="12" cy="12" r="5.6"/>
      <circle cx="12" cy="12" r="2.8"/>
      <circle cx="12" cy="12" r="0.9" fill="{a}" stroke="none"/>
    """),
    "scan": ("lime", """
      <path d="M6.5 9.4V8.4a1.9 1.9 0 0 1 1.9-1.9h1M14.6 6.5h1a1.9 1.9 0 0 1 1.9 1.9v1M17.5 14.6v1a1.9 1.9 0 0 1-1.9 1.9h-1M9.4 17.5h-1a1.9 1.9 0 0 1-1.9-1.9v-1"/>
      <path d="m9.2 12 1.9 1.9 3.8-3.9"/>
    """),
    "folder": ("rose", """
      <path d="M5.5 8.2a1.7 1.7 0 0 1 1.7-1.7h2.8l1.4 1.8h5.4a1.7 1.7 0 0 1 1.7 1.7v5.8a1.7 1.7 0 0 1-1.7 1.7H7.2a1.7 1.7 0 0 1-1.7-1.7z"/>
    """),
    "book": ("blue", """
      <path d="M12 5.6H8a1.7 1.7 0 0 0-1.7 1.7v7.8A1.7 1.7 0 0 0 8 16.8h4zM12 5.6h4a1.7 1.7 0 0 1 1.7 1.7v7.8a1.7 1.7 0 0 1-1.7 1.7h-4z"/>
    """),
    "doc": ("ink", """
      <path d="M8.2 5.5h5.3l2.7 2.7v8.6a1.7 1.7 0 0 1-1.7 1.7H8.2a1.7 1.7 0 0 1-1.7-1.7V7.2a1.7 1.7 0 0 1 1.7-1.7z"/>
      <path d="M13.5 5.5v2.7h2.7M9.4 12h4.4M9.4 14.8h3"/>
    """),
    "lock": ("rose", """
      <rect x="6.4" y="10.8" width="11.2" height="7.4" rx="2"/>
      <path d="M9 10.8V8.8a3 3 0 0 1 6 0v2"/>
      <circle cx="12" cy="14" r="1.05" fill="{a}" stroke="none"/>
      <path d="M12 14.2v1.5"/>
    """),
    "pencil": ("cyan", """
      <path d="M6.4 17.6l1.4-4.1 6.7-6.7 3 3-6.7 6.7z"/>
      <path d="M7.8 13.5l3 3M13.4 7.9l3 3"/>
    """),
    "merge": ("violet", """
      <circle cx="16" cy="10.4" r="1.9"/>
      <circle cx="7.8" cy="6.2" r="1.15" fill="{a}" stroke="none"/>
      <circle cx="7.8" cy="17.8" r="1.15" fill="{a}" stroke="none"/>
      <path d="M7.8 7.4v9.2M7.8 13.6c0-1.9 1.5-3.2 3.4-3.2h2.9"/>
    """),
    "play": ("cyan", """
      <rect x="5.5" y="6.5" width="13" height="11" rx="2.2"/>
      <path d="m10.2 9.2 4.8 2.8-4.8 2.8z"/>
    """),
}

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">
  <rect x="0.5" y="0.5" width="23" height="23" rx="6" fill="{ground}" stroke="{accent}" stroke-opacity="0.38"/>
  <g fill="none" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{glyph}
  </g>
</svg>
"""


def main() -> int:
    for name, (key, glyph) in ICONS.items():
        assert key in PALETTE and key not in {"ground"}, name
        accent = PALETTE[key]
        body = dedent(glyph).strip().replace("\n", "\n    ").format(a=accent)
        svg = TEMPLATE.format(ground=PALETTE["ground"], accent=accent, glyph="\n    " + body)
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
        print(f"{name}.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
