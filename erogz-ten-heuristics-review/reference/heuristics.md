# The 10 usability heuristics

Rules of thumb for interaction design, by Jakob Nielsen (1994, from Molich &
Nielsen 1990). Source and full article:
<https://www.nngroup.com/articles/ten-usability-heuristics/>. The definitions
below are short paraphrases; the article owns the long form.

Use them as a lens during a walkthrough. They are not a checklist to satisfy
one by one.

## 1. Visibility of system status

Keep the user informed about what is happening, with feedback in time.

Look for: a background action with no progress indicator; a button that gives
no pressed or loading state; a save that leaves the screen unchanged, so the
user cannot tell it worked; data with no timestamp that may be stale; a
multi step flow with no "step 2 of 4".

## 2. Match between the system and the real world

Speak the user's language and follow real world order and conventions.

Look for: internal jargon, database field names, or invented abbreviations in
labels; icons whose meaning only the team knows; steps ordered by the system's
architecture instead of the user's workflow.

## 3. User control and freedom

Mistakes happen. Every action needs a clear exit, and destructive ones an undo.

Look for: no cancel or back in a modal or long flow; delete with no undo or
trash; automatic advance that traps the user; a wizard that cannot be left without
losing everything typed.

## 4. Consistency and standards

Same thing, same word, same place. Follow platform and industry convention.

Look for: one action called "delete", "remove" and "clear" in three places;
the primary button moving around; links styled as buttons or the reverse; a
control that breaks platform behaviour (back navigation, Enter to submit).

## 5. Error prevention

Stop the error before it happens; a good message is the fallback.

Look for: free text input where a constrained choice exists; a single click action
whose effect cannot be taken back; a format the form accepts and then rejects;
no sensible defaults; steps that force the user to carry values in their head.

## 6. Recognition rather than recall

Show options and values; do not make the user remember another screen.

Look for: codes or IDs the user must memorise; information from an earlier
step needed later but not repeated; settings whose current value is invisible;
unlabelled icons in a core task.

## 7. Flexibility and efficiency of use

Shortcuts for experts, without blocking first timers.

Look for: no keyboard path for a task done many times a day; no recent or saved
items; one rigid way to do a frequent job; no bulk action where volume is the
norm.

## 8. Aesthetic and minimalist design

Every extra element competes with what matters.

Look for: several equal weight calls to action; decoration where content should
be; the same information repeated; instructions for a step the user has already
passed. This is about focus, not about removing all visual design.

## 9. Help users recognise, diagnose and recover from errors

Plain language, the exact problem, and a way out.

Look for: "Something went wrong" or an error code; an error that does not name
the field; a message far from its cause; a correct message with no action to
fix it.

## 10. Help and documentation

The interface should not need docs. When it does, they must be findable,
task focused and concrete.

Look for: no help at the moment of confusion; documentation describing features
instead of tasks; help that opens a new tab and loses the user's state.

## Severity scale

Combines **frequency** (how often it hits), **impact** (how hard it is to
overcome) and **persistence** (does it repeat). Add market impact when it is
known. Source:
<https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/>.

| Rating | Meaning |
|--------|---------|
| 0 | Not a usability problem |
| 1 | Cosmetic: fix only if there is spare time |
| 2 | Minor: low priority |
| 3 | Major: high priority |
| 4 | Catastrophe: fix before release |
