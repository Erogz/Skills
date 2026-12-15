<div align="center">
  <img src="assets/banner.svg" alt="Skills by Erogz" width="100%">

  <br>

  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22d3ee?style=flat-square&labelColor=0f172a" alt="MIT"></a>
  <img src="https://img.shields.io/badge/skills-5-38bdf8?style=flat-square&labelColor=0f172a" alt="5 skills">
  <img src="https://img.shields.io/badge/skillspector%20by%20NVIDIA-0%20risk-76b900?style=flat-square&labelColor=0f172a" alt="SkillSpector by NVIDIA, 0 risk">
  <img src="https://img.shields.io/badge/format-SKILL.md-a78bfa?style=flat-square&labelColor=0f172a" alt="SKILL.md">

  <h3>Agent skills that earn their context.</h3>

  <p>
    Small, focused packages that teach an agent one thing well.<br>
    Every one of them is scanned, tested in a fresh session, and documented.
  </p>

  <p>
    <a href="#install"><b>Install</b></a> ·
    <a href="#watch"><b>Watch</b></a> ·
    <a href="#available-skills"><b>Skills</b></a> ·
    <a href="#quality-gate"><b>Quality gate</b></a> ·
    <a href="https://erogz.github.io/Skills/"><b>Website</b></a>
  </p>
</div>

---

## <sub><img src="assets/icons/play.svg" width="24" height="24" alt="" align="top"></sub> Watch

https://github.com/user-attachments/assets/5a0ca455-b319-4a31-a515-0fa57c8b7fcc

## <sub><img src="assets/icons/download.svg" width="24" height="24" alt="" align="top"></sub> Install

```bash
npx skills@1.10.1 add Erogz/Skills
```

<details>
<summary>Manual install</summary>

Copy a skill folder into your agent's skills directory:

```bash
git clone https://github.com/Erogz/Skills
cp -r Skills/<skill-name> ~/.agents/skills/
```

Most agents read `SKILL.md` from that directory. The folder name has to match
the `name` in the frontmatter.
</details>

## <sub><img src="assets/icons/grid.svg" width="24" height="24" alt="" align="top"></sub> Available skills

| Skill | What it does |
| :--- | :--- |
| <img src="assets/icons/search.svg" width="20" height="20" alt="" align="absmiddle"> [`erogz-ten-heuristics-review`](erogz-ten-heuristics-review/SKILL.md) | Severity rated usability review of a screen or flow against the 10 usability heuristics. |
| <img src="assets/icons/a11y.svg" width="20" height="20" alt="" align="absmiddle"> [`erogz-wcag-2-2-audit`](erogz-wcag-2-2-audit/SKILL.md) | Accessibility audit against WCAG 2.2 AA, with a success criterion and evidence per failure. |
| <img src="assets/icons/gauge.svg" width="20" height="20" alt="" align="absmiddle"> [`erogz-core-web-vitals-review`](erogz-core-web-vitals-review/SKILL.md) | LCP, INP and CLS review from field data, with the cause and the fix per metric. |
| <img src="assets/icons/type.svg" width="20" height="20" alt="" align="absmiddle"> [`erogz-interface-copy-review`](erogz-interface-copy-review/SKILL.md) | Interface copy review across buttons, labels, errors and empty states, as a before and after table. |
| <img src="assets/icons/shield.svg" width="20" height="20" alt="" align="absmiddle"> [`erogz-appsec-assessment`](erogz-appsec-assessment/SKILL.md) | Security assessment for web, API, mobile and desktop apps: permission gate, OWASP standards, verified findings with CVSS 4.0 and a fix. |

`erogz` is the index skill. It reads the task and loads the skills it needs,
at most three, in a fixed order. Ask for it by name when you do not know which
skill fits.

<img src="assets/erogz-ten-heuristics-review.svg" alt="erogz-ten-heuristics-review: the 10 usability heuristics by Jakob Nielsen, severity 0 to 4" width="100%">

<img src="assets/erogz-wcag-2-2-audit.svg" alt="erogz-wcag-2-2-audit: WCAG 2.2 AA audit, 4.5:1 text contrast, 24x24 target size, 200% zoom" width="100%">

<img src="assets/erogz-core-web-vitals-review.svg" alt="erogz-core-web-vitals-review: field data at p75, LCP 2.5s, INP 200ms, CLS 0.1" width="100%">

<img src="assets/erogz-interface-copy-review.svg" alt="erogz-interface-copy-review: three part errors, one verb per action, before and after table" width="100%">

<img src="assets/erogz-appsec-assessment.svg" alt="erogz-appsec-assessment: security assessment for web, API, mobile and desktop, permission gate, ASVS 5.0, CVSS 4.0" width="100%">

Each folder in this repo is one skill, and every folder is self contained.
Nothing outside it is required.

## <sub><img src="assets/icons/chat.svg" width="24" height="24" alt="" align="top"></sub> Use

Ask in your own words:

```
review the checkout flow at https://example.com
task: rebook an order I cancelled yesterday
```

For the usability review, the skill runs in six steps, and the report keeps
that order.

<img src="assets/workflow.svg" alt="Six steps: scope, states, walk, map, rate, report" width="100%">

You get back a scope line, a findings table with the evidence for each finding,
a severity from 0 to 4, the three fixes worth doing first, what already works,
and what could not be checked. No scripts, no network calls, no dependencies.

## <sub><img src="assets/icons/target.svg" width="24" height="24" alt="" align="top"></sub> What a skill has to be

A skill is added only if it is one of these:

1. **Knowledge the model cannot guess**: an environment, a rule, a real usage
   of a tool.
2. **A repeated multi step workflow**: same steps, same order, every time.
3. **Taste or calibration**: always this format, this tone, these checks.

General advice ("write good code") is not a skill. It costs context and pays
nothing back.

## <sub><img src="assets/icons/scan.svg" width="24" height="24" alt="" align="top"></sub> Quality gate

<img src="assets/security.svg" alt="SkillSpector by NVIDIA: 0/100 risk score, 0 findings, 100% coverage" width="100%">

Every skill is scanned with [SkillSpector](https://github.com/NVIDIA/SkillSpector),
the open source scanner NVIDIA runs as part of its Verified Skills pipeline. A
skill enters this repo only if it comes back clean.

```bash
skillspector scan <skill-name>/ --no-llm --fail-on-findings
```

A risk score of **0** is the bar. Anything above that is a bug: the finding gets
fixed and the scan repeated. Known false positives are written down with their
rule ID and reason in the commit that adds them.

The repo itself is held to the same bar. It currently reports `0/100` with 0
issues, and the scan exits `0`.

## <sub><img src="assets/icons/folder.svg" width="24" height="24" alt="" align="top"></sub> Layout

```
<skill-name>/
  SKILL.md      # frontmatter + instructions
  scripts/      # optional, runnable code
  reference/    # optional, loaded on demand
  VERSION       # optional, upstream pin
```

## <sub><img src="assets/icons/book.svg" width="24" height="24" alt="" align="top"></sub> Sources

Skills that build on published material credit it in their own folder.

The 10 usability heuristics belong to **Jakob Nielsen**, a Danish usability
pioneer who cofounded the Nielsen Norman Group with Don Norman. He published
this set in 1994, refining the heuristics he developed with Rolf Molich in 1990.
Full article:
[nngroup.com](https://www.nngroup.com/articles/ten-usability-heuristics/).

The security assessment follows the current OWASP standards: Top 10:2025,
ASVS 5.0, API Security Top 10:2023 and MASVS. Severity uses CVSS v4.0 from
FIRST. All of its standard lists, playbooks and scoring rules are embedded in
the skill folder, so it works without network access.

## <sub><img src="assets/icons/doc.svg" width="24" height="24" alt="" align="top"></sub> License

[MIT](LICENSE) © Erogz
