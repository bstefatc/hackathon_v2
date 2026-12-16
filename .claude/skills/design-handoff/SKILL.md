---
name: design-handoff
description: How the spec agent turns the UI prototype ($INPUT/app/index.html and $INPUT/screens/) into output/spec/ux.md, a developer handoff that builders can implement without guessing. Preloaded into the spec agent.
---

# Design handoff (harness edition)

Adapted from Anthropic's knowledge-work-plugins `design/skills/design-handoff` (Apache-2.0).
Modified for this harness; see `SOURCE.md`.

`ux.md` is the only design document builders read. Whatever it leaves out, a builder guesses,
and the reviewer then reports the guess as UI drift. So name everything a screen needs. The
requirements win over the prototype: each conflict becomes a D-n, and `ux.md` follows the
requirements (Constitution, **Requirements vs prototype**).

## Principles

1. **Don't assume.** If a state, label or behaviour isn't written down, the builder will invent
   it. Write it down, or record a D-n that cuts it.
2. **Tokens, not values.** The prototype's tokens are already extracted to
   `output/spec/tokens.json`, and the skeleton slice copies `output/spec/tokens.css` into the
   app verbatim. The token table lists every one of them by its exact name and value (the gate
   checks each name), then the shadcn and Tailwind names the app maps onto them
   (`--primary: var(--pine)`, `rounded-lg` = `var(--r)`). Name any other font size, radius or
   spacing once there too. Screens then refer to a name, never to a hex value or a pixel size.
3. **Show every state:** default, loading, empty, error, disabled and success, wherever the
   screen can be in it.
4. **Copy is exact.** Put headings, button labels, empty-state text and error messages in
   quotes, exactly as they should appear. Use the prototype's English copy where it has it.

## Output: `output/spec/ux.md`

```markdown
# UX

## Tokens
| Token | Value | Usage |
(colors, typography, radius, spacing, shadows: once, here)

## Shell
Navigation, header, per-role menu items, page title per route (`<title>`).

## Screen: <name> (route, roles, REQ IDs)
Purpose: one line.
Layout at 1280 px: regions top to bottom, and the number of columns of each (for example
  "two columns: card list 1/3, card view 2/3"). Layout at 390 px: what stacks or hides.
  Reference capture: the `$INPUT/screens/` file it follows, if any.
Components: shadcn names (Card, Dialog, Tabs, Badge, Button, Input, Skeleton, …) and props
  that matter (variant, size).
| Element | State | Behaviour and copy |
(every state above that applies; validation messages match the API error codes in requirements.md)
Edge cases: long names and messages (truncate or wrap), zero items, large numbers.
Accessibility: focus order, labels for inputs and icon buttons, keyboard use of dialogs and tabs,
  what is announced after an action (toast text).
```

Keep it terse: tables and short lines, no rationale prose, no motion spec beyond what the
design shows. Aim for one screen group per page, and under about 300 lines in total.

## Reading the inputs

- `$INPUT/app/index.html` is about 1,000 lines: CSS first, then the demo data, then one
  render function per route (`#/halls`, `#/station/<id>/guide`, …). Its custom properties are
  in `output/spec/tokens.json` already; take type sizes and layout (grid and flex columns)
  from its CSS, and screens, states and copy from the render functions and their messages.
  Map its routes to React Router paths.
- `$INPUT/app/README.md` and `$INPUT/README.md` list the routes and screens and say what
  each step shows; use them as the screen inventory.
- `$INPUT/screens/*.png` show layout at 1280 px and 390 px. They predate 15 December 2026
  (Ukrainian UI; screens 11–14 are removed steps): take layout from them, never copy or
  status names. Where they differ from `index.html`, `index.html` wins. Name the capture each
  screen follows: the reviewer compares the app's screenshots with it.
- Add the role picker (Constitution, **Identity**) as the first screen, built from the
  prototype's "Working as" switch.
- Prototype screens of removed steps (interim card, review dates) are listed under
  "Not built", with the D-n.
