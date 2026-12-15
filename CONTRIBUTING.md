# <img src="assets/icons/pencil.svg" width="22" height="22" alt=""> Contributing

Thanks for taking the time to improve the collection. This repo stays small on
purpose: each skill is one self contained folder that teaches an agent one job
well.

## <sub><img src="assets/icons/target.svg" width="24" height="24" alt="" align="top"></sub> Before you start

A new skill is added only if it covers one of these:

1. **Knowledge a model cannot guess**: an environment, a rule, a real usage of a tool.
2. **A repeated multi step workflow**: same steps, same order, every time.
3. **Taste or calibration**: always this format, this tone, these checks.

General advice ("write good code") is not a skill. It costs context and pays
nothing back.

Open an issue before a new skill or a large change, so the scope is agreed
before you write files.

## <sub><img src="assets/icons/grid.svg" width="24" height="24" alt="" align="top"></sub> Add or change a skill

Keep every skill folder self contained. Nothing outside it may be required at
runtime:

```
<skill-name>/
  SKILL.md      # frontmatter + instructions
  scripts/      # optional, runnable code
  reference/    # optional, loaded on demand
  VERSION       # optional, upstream pin
```

- The folder name and the frontmatter `name` must match.
- Write instructions in plain imperative English, short and direct. No marketing copy.
- Keep every skill working without network access. Lists, thresholds and test
  steps from an external standard belong inside `reference/`.
- Do not add secrets, tokens, personal paths or unpinned install commands.
- Match the existing skill style and reference layout.

## <sub><img src="assets/icons/scan.svg" width="24" height="24" alt="" align="top"></sub> Quality gate

Every skill must pass the scanner with a zero score:

```bash
skillspector scan <skill-name>/ --no-llm --fail-on-findings
```

A skill is not ready until it has been loaded in a fresh session and used once.
Say in the pull request what you tested and what you could not test.

## <sub><img src="assets/icons/merge.svg" width="24" height="24" alt="" align="top"></sub> Pull requests

Keep one pull request to one skill or one concern. The pull request template
has the short checklist. When you add a skill, update `README.md` with a table
row and a 20px icon from `assets/icons/`, add a new icon to
`assets/icons/build.py` if none fits, and add the skill card in `assets/`.
