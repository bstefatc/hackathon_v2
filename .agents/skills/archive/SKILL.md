---
name: archive
description: Move app/ and output/ into an ignored runs/ snapshot so the next /entry run starts from an empty app. Asks before it moves anything.
disable-model-invocation: true
---

# Archive

`python3 harness/clean.py` takes the whole working app out of the tree. It has no dry run and
no undo, so the user decides after seeing what moves. Run everything from the repository root.

1. **Inspect.** Run `find . -maxdepth 1 -type d \( -name app -o -name output -o -name 'run-*' \)`,
   `git status --short app output` and `date +%Y%m%d-%H%M%S`. If neither `app/` nor
   `output/` exists, say there is nothing to archive and stop. `run-*/` folders are older archives
   in the root, which the script also files under `runs/`.
2. **Show the plan.** Tell the user:
   - which of `app/` and `output/` exist and will move, each in full, with the installed packages and
     local database;
   - their destination, `runs/run-<timestamp>/`, with the time you just read. The script takes
     its own timestamp when it runs, so the last digits will differ;
   - any `run-*/` folder you found: it moves to `runs/` under its own name;
   - that `runs/` is ignored by git: tracked files will show as deleted, and uncommitted changes,
     which you list, will exist only in the snapshot;
   - that an empty `output/` is created, so the traceability ledger and the decisions log start over.
3. **Ask** whether to go ahead, and end your turn. Only a yes given after this plan counts: the
   command that started this skill is not one. On anything else, stop and change nothing.
4. **Archive.** Run `python3 harness/clean.py`. It prints
   `clean: moved app, output to runs/run-<timestamp>`, with the directories it found.
5. **Report** the path it printed, and how to restore: move each directory back from it, after removing
   the new empty `output/`.

Done when the printed destination exists and holds `app/` and `output/`, whichever step 1 found, and
no `run-*/` folder is left in the root.
