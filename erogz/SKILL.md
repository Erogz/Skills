---
name: erogz
description: >
  Entry point for the Erogz skill collection. Use when the user says "erogz",
  asks which skill is available or which review to run, or names a review
  topic without naming the skill (usability, accessibility, performance,
  interface copy). Routes to exactly one skill.
license: MIT
---

# Erogz skills

This is an index, not a review. Read it, pick one skill, load that skill, and
follow it. Never load all of them at once.

| The task | Load |
| :--- | :--- |
| UX review, usability audit, Nielsen heuristics, severity per finding | `ten-heuristics-review` |
| Accessibility audit, WCAG, screen reader, keyboard, contrast | `wcag-2-2-audit` |
| Page speed, LCP, INP, CLS, Lighthouse, field data | `core-web-vitals-review` |
| Buttons, labels, error messages, empty states, tone | `interface-copy-review` |

## How to route

1. Read the user's task, not their words. A checkout screen with unreadable
   errors can be any of the four.
2. Pick the one that changes what you do first. Accessibility and performance
   are measured, usability and copy are judged.
3. If two fit and the order matters, ask one short question. Otherwise start
   with the one that produces findings fastest and say what you skipped.
4. State the choice in one line: "Loading wcag-2-2-audit for this."

## When the user just says "erogz"

List the four skills, one line each, with what each one answers. Then ask what
the task is. Do not start a review without a screen, URL or text to look at.
