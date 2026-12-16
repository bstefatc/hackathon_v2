# Source

Adapted from `design/skills/design-handoff/SKILL.md` in
[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), commit
`da38ec1ee89d41e5380e652a97382695003396e7`, Apache License 2.0 (see `LICENSE`; the upstream root
LICENSE file has stray text after the license terms, so the standard Apache-2.0 text is included here).

This file was modified (Apache-2.0 §4(b)):

- **Kept:** the four principles (don't assume, tokens not values, show every state, and exact
  copy as the content spec), and the per-screen sections (layout, tokens, components, states and
  interactions, responsive, edge cases, accessibility notes).
- **Changed:** the output is `output/spec/ux.md` in a fixed skeleton; tokens are named as the
  shadcn CSS variables or Tailwind names; the input is the UI prototype (`$INPUT/app/index.html` and `$INPUT/screens/`)
  instead of Figma; requirements-vs-prototype conflicts become D-n decisions.
- **Removed:** the `/design-handoff $ARGUMENTS` usage, the connector sections (Figma, project
  tracker) and the tips; the animation table and "describe the why" (no rationale prose, to
  keep `ux.md` short for every builder that reads it).
