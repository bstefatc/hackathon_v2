# Design handoff

For the `spec` role: how to write `output/spec/ux.md`, a handoff that builders can implement
without guessing. Adapted from Anthropic's knowledge-work-plugins (Apache-2.0, modified, see
[SOURCES.md](SOURCES.md)).

`ux.md` is the only design document builders read. Whatever it leaves out, a builder guesses, and
the reviewer reports the guess as drift.

## No screens touched

If no target changes what a user sees, the whole file is `# UX` and a line that starts
`No UI changes`, followed by a reason that opens with the target ID:
`No UI changes: US-4.2 only changes an API check.` The gate reads "to", "in", "on", "except" and
similar words right after the phrase as narrowing it, and then expects screens.

## Principles

1. **Write it down or cut it.** A state, label or behaviour that is not in `ux.md` gets invented.
   If the inputs do not settle it, pick the simplest reading and state it here; record a
   decision only when it meets the constitution's bar.
2. **Tokens, not values.** Screens refer to a colour, size, radius or spacing by its name.
3. **Show every state** the screen can be in: default, loading, empty, error, disabled, success.
4. **Copy is exact.** Headings, button labels, empty-state text and error messages stand in
   quotes, word for word.

## Sources

- **The app as it is.** For a screen that exists, read its code first (`app/MAP.md`), keep its
  patterns, and describe what changes and what must stay.
- **The stories and requirements** give the behaviour, roles and messages. They win over the prototype.
- **The prototype**, if there is one, for the screens the targets touch, or for every target
  screen of a fresh app. `docs/prototype/app/index.html` gives layout, states and copy; the READMEs
  list the screens; `screens/` shows reference captures. Read long files in parts. The project
  conventions say which of these files are out of date.
- **With no prototype**, design from the stories, the project conventions and the app's
  existing screens.

## Output: `output/spec/ux.md`

```markdown
# UX

## Tokens
| Token | Value | Usage |

## Shell
Navigation, header, menu items per role, page title per route. Only what changes.

## Screen: <name> (route, roles, target IDs)
Purpose: one line.
Layout: regions top to bottom with the columns of each, at desktop width ("two columns: list 1/3,
  detail 2/3"), then what stacks or hides at phone width. Reference capture, if any.
Components: names from the app's component library, with the variant or size that matters.
| Element | State | Behaviour and copy |
Edge cases: long text (truncate or wrap), zero items, large numbers.
Accessibility: focus order, labels for inputs and icon buttons, keyboard use, what is announced
  after an action.
```

- Keep the `## Screen: <name>` form: the gates match each name to a row of the plan's
  `| Screen |` table. The name ends at the first `(`.
- **Tokens.** If `output/spec/tokens.json` exists, the table lists every token in it by its exact
  name and value (the gate checks each name), then the app's theme names that map onto it.
  Otherwise list only the app's theme names the screens use, and any new one.
- Each validation and error message matches a status and code in `output/spec/requirements.md`.
- Tables and short lines, under about 300 lines. Leave out rationale and any motion the design
  does not show.
- List what the prototype shows and this run leaves out under `## Not built`, with the reason.
