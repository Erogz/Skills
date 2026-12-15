# WCAG 2.2 level AA, the parts that decide findings

Source: <https://www.w3.org/TR/WCAG22/>. Criteria are quoted as numbers and
short paraphrases. The standard owns the exact wording.

## Numeric thresholds

| Requirement | Value | Criterion |
| :--- | :--- | :--- |
| Text contrast | 4.5:1 | 1.4.3 |
| Large text contrast | 3:1 (18pt, or 14pt bold) | 1.4.3 |
| UI component and graphic contrast | 3:1 | 1.4.11 |
| Target size | 24x24 CSS px, with exceptions | 2.5.8 (2.2) |
| Text resize | up to 200% without loss | 1.4.4 |
| Reflow | 320 CSS px wide, no 2D scrolling | 1.4.10 |
| Text spacing override | line height 1.5, paragraph 2, letter 0.12, word 0.16 | 1.4.12 |
| Flashes | no more than three per second | 2.3.1 |

## Criteria that produce most findings

- **1.1.1** Every image and icon has a text alternative. Decorative images are
  empty, not missing.
- **1.3.1** Structure is in the markup: headings in order, lists as lists, table
  headers as headers.
- **1.3.5** Input purpose is machine readable (autocomplete on name, email,
  tel, address fields).
- **1.4.1** Color is never the only signal.
- **1.4.13** Hover and focus content can be dismissed, hovered over, and stays
  until no longer needed.
- **2.1.1** Everything works with a keyboard. Custom widgets included.
- **2.1.2** No keyboard trap. Modals return focus.
- **2.2.2** Moving or automatically updating content can be paused, stopped or hidden.
- **2.4.3** Focus order follows the visual and reading order.
- **2.4.7** Focus is visible on every element. A removed outline is a failure
  unless a replacement meets contrast.
- **2.4.11 (2.2)** A focused element is not entirely hidden by author content.
  Sticky headers and cookie banners are the usual cause.
- **2.5.3** The accessible name contains the visible label text.
- **2.5.7 (2.2)** Anything draggable has a single pointer alternative.
- **2.5.8 (2.2)** Targets are at least 24x24 CSS px, or spaced so a 24px circle
  does not overlap the next target.
- **3.2.3** Navigation stays in the same relative order across pages.
- **3.2.6 (2.2)** Help mechanisms (contact, chat, self help) keep the same
  relative order on every page.
- **3.3.1** Errors are described in text, not color alone, and tied to the field.
- **3.3.7 (2.2)** No repeated entry of information already given in the same process.
  Allow selection or autofill.
- **3.3.8 (2.2)** No cognitive function test in authentication. Paste and
  password managers must work.
- **4.1.2** Custom controls expose name, role and value.
- **4.1.3** Status messages are announced without moving focus.

## New in WCAG 2.2

| Criterion | Level |
| :--- | :--- |
| 2.4.11 Focus Not Obscured (Minimum) | AA |
| 2.4.12 Focus Not Obscured (Enhanced) | AAA |
| 2.4.13 Focus Appearance | AAA |
| 2.5.7 Dragging Movements | AA |
| 2.5.8 Target Size (Minimum) | AA |
| 3.2.6 Consistent Help | A |
| 3.3.7 Redundant Entry | A |
| 3.3.8 Accessible Authentication (Minimum) | AA |
| 3.3.9 Accessible Authentication (Enhanced) | AAA |

**4.1.1 Parsing is removed in 2.2.** Do not report it. Duplicate IDs still break
carousels, labels and focus management, so report the actual user impact under
the criterion it affects.

## EN 301 549, current state

- The version cited in the Official Journal is EN 301 549 v3.2.1 (2021), built
  on WCAG 2.1 AA.
- v4.1.1 was published in September 2026. It adopts WCAG 2.2 and adds an annex
  for the European Accessibility Act.
- v4.1.1 is not yet the legal reference. Audit against WCAG 2.2, which covers
  both versions.

## Method notes

- Contrast: compute from the rendered foreground and background. Semi
  transparent overlays and gradients need the real composite value.
- Zoom: test the browser zoom and the OS text scaling separately. They break
  in different ways.
- Screen reader: a name that is present but meaningless ("button") is a
  failure. Announce the output, not the presence of the attribute.
- Tool scores drift with the tool version and the rule set. Never put them in
  a findings table.
