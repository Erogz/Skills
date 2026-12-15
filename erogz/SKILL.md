---
name: erogz
description: >
  Entry point for the Erogz skill collection. Use when the user says "erogz",
  asks which skill is available or which review to run, or names a review
  topic without naming the skill (security, usability, accessibility,
  performance, interface copy). Routes to one or more skills, in a sensible
  order.
license: MIT
---

# Erogz skills

This is an index, not a review. Read it, choose the set of skills the task
needs, load them, and follow them.

| The task | Load |
| :--- | :--- |
| Security review, penetration test, OWASP, threat model, "is this app secure" | `erogz-appsec-assessment` |
| UX review, usability audit, Nielsen heuristics, severity per finding | `erogz-ten-heuristics-review` |
| Accessibility audit, WCAG, screen reader, keyboard, contrast | `erogz-wcag-2-2-audit` |
| Page speed, LCP, INP, CLS, Lighthouse, field data | `erogz-core-web-vitals-review` |
| Buttons, labels, error messages, empty states, tone | `erogz-interface-copy-review` |

## How to route

1. **Default to one.** Pick the skill that changes what you do first.
2. **Add a second only when the task holds a second, distinct question.**
   "Checkout errors are confusing and the page is slow" is copy plus
   performance. "Review this screen" is one skill, not five.
3. **Never load all five for a general ask.** That many skills means the
   request is too broad. Ask the user to split it, or take the first pass and
   say what you skipped.
4. **Cap the set at three.** More than that and the output turns into noise.
5. **Run in this order** when more than one is loaded: security,
   accessibility, performance, usability, copy. Blocking risk first, measured
   findings second, judged findings third, text last.

State the set before starting: "Loading erogz-wcag-2-2-audit and
erogz-interface-copy-review for this."

## Combining the output

- Each skill keeps its own report shape. Do not flatten four formats into one
  table without a column that names the method.
- Put blocking and measured findings first, then judged ones.
- **Deduplicate.** One element, one root cause, one finding. Cite the stronger
  source: a security or WCAG criterion beats a heuristic, a measured threshold
  beats an opinion.
- When skills disagree, say so in one line and follow the stricter rule.
- Close with a single ordered fix list, even when several skills produced it.

## When the user just says "erogz"

List the five skills, one line each, with what each one answers. Then ask what
the task is. Do not start a review without a screen, URL, repository or text to
look at.
