# Domain Docs

How the engineering skills should consume this repo's domain documentation. This is a single-context repo.

## Before exploring, read these

- **`docs/knowledge/glossary.md`**: the glossary. Wherever a skill says `GLOSSARY.md`, use this file. Do not create a `GLOSSARY.md` at the root.
- **`docs/decisions.md`**: decisions the team has made.
- **`docs/adr/`**: architecture decision records that touch the area you're about to work in. If the folder doesn't exist, proceed silently; `/domain-modeling` creates it when the first one is needed.

## Use the glossary's vocabulary

When your output names a domain concept (an issue title, a refactor proposal, a test name), use the term as the glossary defines it. If the concept isn't there, either reconsider the word or note the gap for `/domain-modeling`.

## Changing these files

- Glossary edits follow `docs/knowledge/README.md`: each term cites its source, and no solutions go in that folder.
- An ADR is a proposal until the team's decision is recorded in `docs/decisions.md`. Give it a status line: author, date, reviewed by the team or not.

## Flag conflicts

If your output contradicts an ADR or a recorded decision, say so explicitly rather than silently overriding it.
