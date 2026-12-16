"""Build the 24px icon tiles used in README.md and repository docs.

Every icon is drawn by hand inside a 24x24 box: a dark rounded tile from the
repo palette plus one accent stroke glyph. Glyphs share one grammar, 1.7px
stroke, round caps and joins, and stay inside the 6 to 18 safe area.

Each icon carries a small CSS motion layer inside ``@media
(prefers-reduced-motion: no-preference)``. The default and reduced states are
the original static icon. The builder is deterministic and only writes files
whose contents changed.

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

# name: (palette key, glyph markup, motion css). {a} in the glyph and css is
# the resolved accent color. Motion css is wrapped in the reduced-motion media
# query by the template and may only animate transform and opacity.
ICONS = {
    "download": ("cyan", """
      <path class="anim dl-arrow" d="M12 6.5v7.6m0 0 3.1-3.1M12 14.1 8.9 11"/>
      <path d="M6.5 17.5h11"/>
    """, """
  .dl-arrow { animation: dl-bob 2.8s cubic-bezier(0.23, 1, 0.32, 1) infinite; }
  @keyframes dl-bob {
    0%, 100% { transform: translateY(0); }
    45% { transform: translateY(1.4px); }
    62% { transform: translateY(0); }
  }
    """),
    "grid": ("blue", """
      <rect class="anim grid-cell g1" x="6" y="6" width="5.2" height="5.2" rx="1.3"/>
      <rect class="anim grid-cell g2" x="12.8" y="6" width="5.2" height="5.2" rx="1.3"/>
      <rect class="anim grid-cell g3" x="6" y="12.8" width="5.2" height="5.2" rx="1.3"/>
      <rect class="anim grid-cell g4" x="12.8" y="12.8" width="5.2" height="5.2" rx="1.3"/>
    """, """
  .grid-cell { animation: grid-pop 5.2s ease-in-out infinite; }
  .g2 { animation-delay: 0.18s; }
  .g3 { animation-delay: 0.36s; }
  .g4 { animation-delay: 0.54s; }
  @keyframes grid-pop {
    0%, 66%, 100% { transform: scale(1); }
    74% { transform: scale(1.12); }
    82% { transform: scale(1); }
  }
    """),
    "search": ("cyan", """
      <g class="anim lens">
        <circle cx="10.8" cy="10.8" r="4.5"/>
        <path d="m14.2 14.2 3.3 3.3"/>
      </g>
    """, """
  .lens { animation: search-scan 4.6s ease-in-out infinite; }
  @keyframes search-scan {
    0%, 100% { transform: translate(0, 0); }
    30% { transform: translate(1px, 1px); }
    65% { transform: translate(-1px, -1px); }
  }
    """),
    "a11y": ("blue", """
      <g class="anim a11y-fig">
        <circle cx="12" cy="6.7" r="1.65"/>
        <path d="M6.6 10.1c3.5 1 7.3 1 10.8 0M12 10.1v3.6M9.4 17.4 12 13.7l2.6 3.7"/>
      </g>
    """, """
  .a11y-fig { animation: a11y-breathe 4.4s ease-in-out infinite; }
  @keyframes a11y-breathe {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.06); }
  }
    """),
    "gauge": ("amber", """
      <path d="M5.6 15.2a6.4 6.4 0 1 1 12.8 0"/>
      <path class="anim needle" d="m12 15.2 3.2-4.1"/>
      <circle class="gauge-dot" cx="12" cy="15.2" r="1.15" fill="{a}" stroke="none"/>
    """, """
  .needle {
    transform-box: fill-box;
    transform-origin: center;
    animation: gauge-needle 4.8s ease-in-out infinite;
  }
  .gauge-dot { animation: gauge-dot 4.8s ease-in-out infinite; }
  @keyframes gauge-needle {
    0%, 100% { transform: rotate(-8deg); }
    50% { transform: rotate(8deg); }
  }
  @keyframes gauge-dot {
    0%, 100% { opacity: 0.55; }
    50% { opacity: 1; }
  }
    """),
    "type": ("violet", """
      <path class="type-top" d="M6.5 8.2V6.5h11v1.7"/>
      <path class="anim type-stem" d="M12 6.5v11M9.4 17.5h5.2"/>
    """, """
  .type-stem { animation: type-bob 3.4s ease-in-out infinite; }
  .type-top { animation: type-glow 3.4s ease-in-out infinite; }
  @keyframes type-bob {
    0%, 100% { transform: translateY(-0.6px); }
    50% { transform: translateY(0.6px); }
  }
  @keyframes type-glow {
    0%, 100% { opacity: 0.72; }
    50% { opacity: 1; }
  }
    """),
    "shield": ("rose", """
      <path class="anim shield-body" d="M12 5.3 16.9 7.4v3.9c0 3.2-2 5.6-4.9 6.7-2.9-1.1-4.9-3.5-4.9-6.7V7.4z"/>
      <path class="anim shield-check" d="m9.6 11.6 1.7 1.7 3-3.2"/>
    """, """
  .shield-body { animation: shield-breathe 4.4s ease-in-out infinite; }
  .shield-check { animation: shield-check 4.4s ease-in-out infinite; }
  @keyframes shield-breathe {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.045); }
  }
  @keyframes shield-check {
    0%, 100% { opacity: 0.58; transform: scale(0.96); }
    50% { opacity: 1; transform: scale(1.04); }
  }
    """),
    "chat": ("amber", """
      <g class="anim chat-bubble">
        <path d="M6 8.3A2.3 2.3 0 0 1 8.3 6h7.4A2.3 2.3 0 0 1 18 8.3v4.9a2.3 2.3 0 0 1-2.3 2.3h-3.1L9.4 18v-2.5H8.3A2.3 2.3 0 0 1 6 13.2z"/>
        <path class="chat-lines" d="M9.4 9.5h5.2M9.4 12h3.1"/>
      </g>
    """, """
  .chat-bubble { animation: chat-bob 4s ease-in-out infinite; }
  .chat-lines { animation: chat-lines 3.4s ease-in-out infinite; }
  @keyframes chat-bob {
    0%, 100% { transform: translateY(0.6px); }
    50% { transform: translateY(-0.6px); }
  }
  @keyframes chat-lines {
    0%, 100% { opacity: 0.55; }
    50% { opacity: 1; }
  }
    """),
    "target": ("violet", """
      <circle class="anim target-ring" cx="12" cy="12" r="5.6"/>
      <circle class="anim target-mid" cx="12" cy="12" r="2.8"/>
      <circle class="target-dot" cx="12" cy="12" r="0.9" fill="{a}" stroke="none"/>
    """, """
  .target-ring { animation: target-ring 4.6s ease-in-out infinite; }
  .target-mid { animation: target-mid 4.6s ease-in-out infinite; }
  .target-dot { animation: target-dot 2.8s ease-in-out infinite; }
  @keyframes target-ring {
    0%, 100% { opacity: 0.72; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.08); }
  }
  @keyframes target-mid {
    0%, 100% { opacity: 0.85; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.04); }
  }
  @keyframes target-dot {
    0%, 100% { opacity: 0.5; }
    50% { opacity: 1; }
  }
    """),
    "scan": ("lime", """
      <path class="anim scan-frame" d="M6.5 9.4V8.4a1.9 1.9 0 0 1 1.9-1.9h1M14.6 6.5h1a1.9 1.9 0 0 1 1.9 1.9v1M17.5 14.6v1a1.9 1.9 0 0 1-1.9 1.9h-1M9.4 17.5h-1a1.9 1.9 0 0 1-1.9-1.9v-1"/>
      <path class="anim scan-check" d="m9.2 12 1.9 1.9 3.8-3.9"/>
    """, """
  .scan-frame { animation: scan-frame 4.4s ease-in-out infinite; }
  .scan-check { animation: scan-check 4.4s ease-in-out 0.25s infinite; }
  @keyframes scan-frame {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.07); }
  }
  @keyframes scan-check {
    0%, 100% { opacity: 0.55; transform: scale(0.97); }
    50% { opacity: 1; transform: scale(1.03); }
  }
    """),
    "folder": ("rose", """
      <path class="anim folder" d="M5.5 8.2a1.7 1.7 0 0 1 1.7-1.7h2.8l1.4 1.8h5.4a1.7 1.7 0 0 1 1.7 1.7v5.8a1.7 1.7 0 0 1-1.7 1.7H7.2a1.7 1.7 0 0 1-1.7-1.7z"/>
    """, """
  .folder { animation: folder-wiggle 4.8s ease-in-out infinite; }
  @keyframes folder-wiggle {
    0%, 100% { transform: rotate(-2.5deg); }
    50% { transform: rotate(2.5deg); }
  }
    """),
    "book": ("blue", """
      <path class="anim book" d="M12 5.6H8a1.7 1.7 0 0 0-1.7 1.7v7.8A1.7 1.7 0 0 0 8 16.8h4zM12 5.6h4a1.7 1.7 0 0 1 1.7 1.7v7.8a1.7 1.7 0 0 1-1.7 1.7h-4z"/>
    """, """
  .book { animation: book-bob 4.8s ease-in-out infinite; }
  @keyframes book-bob {
    0%, 100% { transform: translateY(-0.6px); }
    50% { transform: translateY(0.6px); }
  }
    """),
    "doc": ("ink", """
      <path class="anim doc-sheet" d="M8.2 5.5h5.3l2.7 2.7v8.6a1.7 1.7 0 0 1-1.7 1.7H8.2a1.7 1.7 0 0 1-1.7-1.7V7.2a1.7 1.7 0 0 1 1.7-1.7z"/>
      <path class="doc-lines" d="M13.5 5.5v2.7h2.7M9.4 12h4.4M9.4 14.8h3"/>
    """, """
  .doc-sheet { animation: doc-float 5s ease-in-out infinite; }
  .doc-lines { animation: doc-lines 4.2s ease-in-out infinite; }
  @keyframes doc-float {
    0%, 100% { transform: translateY(-0.5px); }
    50% { transform: translateY(0.5px); }
  }
  @keyframes doc-lines {
    0%, 100% { opacity: 0.55; }
    50% { opacity: 1; }
  }
    """),
    "lock": ("rose", """
      <rect class="anim lock-body" x="6.4" y="10.8" width="11.2" height="7.4" rx="2"/>
      <path class="anim shackle" d="M9 10.8V8.8a3 3 0 0 1 6 0v2"/>
      <g class="lock-key">
        <circle cx="12" cy="14" r="1.05" fill="{a}" stroke="none"/>
        <path d="M12 14.2v1.5"/>
      </g>
    """, """
  .lock-body { animation: lock-breathe 4.4s ease-in-out infinite; }
  .shackle { animation: lock-shackle 4.4s ease-in-out infinite; }
  .lock-key { animation: lock-key 3.6s ease-in-out infinite; }
  @keyframes lock-breathe {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.035); }
  }
  @keyframes lock-shackle {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-0.7px); }
  }
  @keyframes lock-key {
    0%, 100% { opacity: 0.55; }
    50% { opacity: 1; }
  }
    """),
    "pencil": ("cyan", """
      <g class="anim pencil">
        <path d="M6.4 17.6l1.4-4.1 6.7-6.7 3 3-6.7 6.7z"/>
        <path d="M7.8 13.5l3 3M13.4 7.9l3 3"/>
      </g>
    """, """
  .pencil { animation: pencil-wiggle 3.8s ease-in-out infinite; }
  @keyframes pencil-wiggle {
    0%, 100% { transform: rotate(-4deg); }
    50% { transform: rotate(4deg); }
  }
    """),
    "merge": ("violet", """
      <circle class="anim merge-main" cx="16" cy="10.4" r="1.9"/>
      <circle class="merge-dot merge-a" cx="7.8" cy="6.2" r="1.15" fill="{a}" stroke="none"/>
      <circle class="merge-dot merge-b" cx="7.8" cy="17.8" r="1.15" fill="{a}" stroke="none"/>
      <path d="M7.8 7.4v9.2M7.8 13.6c0-1.9 1.5-3.2 3.4-3.2h2.9"/>
    """, """
  .merge-main { animation: merge-main 4.4s ease-in-out infinite; }
  .merge-dot { animation: merge-dot 3.8s ease-in-out infinite; }
  .merge-b { animation-delay: 0.45s; }
  @keyframes merge-main {
    0%, 100% { opacity: 0.7; transform: scale(0.96); }
    50% { opacity: 1; transform: scale(1.06); }
  }
  @keyframes merge-dot {
    0%, 100% { opacity: 0.5; }
    50% { opacity: 1; }
  }
    """),
    "play": ("cyan", """
      <rect x="5.5" y="6.5" width="13" height="11" rx="2.2"/>
      <g class="anim play-tri">
        <path d="m10.2 9.2 4.8 2.8-4.8 2.8z"/>
      </g>
    """, """
  .play-tri { animation: play-pulse 3.6s ease-in-out infinite; }
  @keyframes play-pulse {
    0%, 100% { transform: translateX(0) scale(1); }
    50% { transform: translateX(0.7px) scale(1.07); }
  }
    """),
}

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">
  <defs>
    <clipPath id="tile"><rect x="0.5" y="0.5" width="23" height="23" rx="6"/></clipPath>
    <style id="motion">
@media (prefers-reduced-motion: no-preference) {{
  .anim {{ transform-box: fill-box; transform-origin: center; }}
{css}
  .glint {{ transform-box: fill-box; transform-origin: center; animation: glint {glint_duration}s linear infinite; animation-delay: {glint_delay}; }}
  @keyframes glint {{
    0%, 80% {{ opacity: 0; transform: translateX(-12px); }}
    84% {{ opacity: 0.32; }}
    90% {{ opacity: 0.32; transform: translateX(12px); }}
    92%, 100% {{ opacity: 0; transform: translateX(12px); }}
  }}
}}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="23" height="23" rx="6" fill="{ground}" stroke="{accent}" stroke-opacity="0.38"/>
  <g fill="none" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
{glyph}
  </g>
  <g clip-path="url(#tile)">
    <g class="glint" opacity="0">
      <rect x="-4" y="-30" width="5" height="84" fill="#ffffff" fill-opacity="0.85" transform="rotate(24 12 12)"/>
    </g>
  </g>
</svg>
"""


def write_if_changed(path: pathlib.Path, content: str) -> bool:
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    for index, (name, (key, glyph, css)) in enumerate(ICONS.items()):
        assert key in PALETTE and key not in {"ground"}, name
        accent = PALETTE[key]
        body = dedent(glyph).strip().replace("\n", "\n    ").format(a=accent)
        rules = dedent(css).strip().replace("\n", "\n  ")
        assert "{a}" not in rules, name
        glint_delay = "0s" if index == 0 else f"-{(index % 8) * 0.8:.2f}s"
        svg = TEMPLATE.format(
            ground=PALETTE["ground"],
            accent=accent,
            glyph="    " + body,
            css="  " + rules,
            glint_duration=7.2,
            glint_delay=glint_delay,
        )
        changed = write_if_changed(OUT / f"{name}.svg", svg)
        print(f"{name}.svg" + ("" if changed else " (unchanged)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
