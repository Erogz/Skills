# Core Web Vitals, thresholds and attribution

Source: <https://web.dev/articles/vitals>. Thresholds and method notes are
paraphrased.

## Thresholds

| Metric | Good | Needs improvement | Poor | Measures |
| :--- | :--- | :--- | :--- | :--- |
| LCP | 2.5s or less | 2.5s to 4.0s | over 4.0s | loading |
| INP | 200ms or less | 200ms to 500ms | over 500ms | responsiveness |
| CLS | 0.1 or less | 0.1 to 0.25 | over 0.25 | visual stability |

Thresholds apply at the **75th percentile** of page loads, per device type.
A page passes only when all three metrics are in the good range.

## Field and lab

- **Field**: real users, 28 day rolling window in CrUX, or your own RUM. This
  is the only data that maps to the thresholds.
- **Lab**: synthetic, fixed device and network profile. Useful to reproduce a
  cause, useless as a verdict.
- CrUX has no data for low traffic URLs. Say so instead of substituting lab
  numbers.

## Attribution

### LCP

| Phase | What it means | Typical fix |
| :--- | :--- | :--- |
| TTFB | server response start | caching, CDN, fewer redirects, faster queries |
| Resource load delay | time before the image starts loading | preload, remove lazy loading, earlier discovery |
| Resource load duration | download time | compression, format, size, CDN |
| Element render delay | time to paint after load | unblock render, remove client side rendering for the hero |

### INP

| Phase | What it means | Typical fix |
| :--- | :--- | :--- |
| Input delay | main thread busy before the handler runs | fewer long tasks, defer scripts, yield |
| Processing | handler and framework work | smaller updates, avoid full re-render, move work off thread |
| Presentation | style and layout before paint | avoid layout thrash, batch DOM reads and writes |

### CLS

| Cause | Fix |
| :--- | :--- |
| Image or video without dimensions | width and height, or aspect ratio |
| Ad, banner or cookie notice inserted at the top | reserve the space, overlay instead of push |
| Web font metrics swap | `font-display`, size adjusted fallback, preload |
| Animation on top, left, width or height | transform and opacity instead |
| Late content inserted above existing content | append below, or reserve space |

## Measurement traps

- **FID is retired.** INP replaced it as the interactivity metric in 2024. A
  report that still uses FID is out of date.
- **TTFB is not a Core Web Vital.** It is a diagnostic for LCP.
- **Page averages hide the problem.** Use the 75th percentile.
- **Lab scores move with the tool version.** Lighthouse 12 and Lighthouse 10
  do not produce identical numbers for the same URL.
- **Mobile and desktop are separate cohorts.** Never mix them.
- **Single page loads are not a sample.** Ten runs of one URL say nothing about
  the site.
- **Third party tags run on your main thread.** Report the tag, the vendor and
  the cost, even when you cannot change it.

## Reporting scale

Put the metric value, the segment and the date in the same row. A number
without a segment is not a finding.
