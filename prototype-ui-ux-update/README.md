> **Status.** Draft prototype orchestrated by Gemini 4 Neon with GPT-6.3 Astra workers, 15 December 2026. Not reviewed by the team. Not a team decision. All station data and safety classifications are synthetic.

# Bench Guide v3.2 · UI/UX Prototype (`prototype-ui-ux-update`)

Zero-dependency local prototype: static HTML/CSS/vanilla JS UI served on loopback (`127.0.0.1`) by CPython 3.10+ stdlib + SQLite 3.37+ (`STRICT`).

From the repository root:

```powershell
python -B prototype-ui-ux-update/run.py
```

Open <http://127.0.0.1:8765/> if the browser does not open automatically.
Allow new tabs for PDF previews. Press Ctrl+C to stop.

Use `--no-browser` to skip launch, `--port 0` to choose a free port, or `--db <path>` to choose a SQLite file.
Electronics saves to `.bench_guide_data/electronics.db`. Use `--hall WOODCRAFT` for a separate `woodcraft.db`.
Keep local databases out of Git. **Reset Demo** replaces edits in the selected hall.
The role selector simulates permissions. Use synthetic text only and leave personal details out of notes.

## Six-step Electronics demo

Start with fresh demo data. The checks and paper movements below are simulated.

1. **Publish the first card at `ST-05`.** As **Setup Tech**, open **Hollow → FORGE Rejects**.
   Expand **Other Version Exists**, compare the pages and use **Link to Station…** on `HOL-90001` to select `ST-05`.
   Open **Floor → Checks & Swaps → ST-05**. On the amber draft, choose **Write & Bench-Check Card**.
   Edit a step, describe the change, tick both Bench Check boxes and leave immediate hanging checked.
   Choose **Verify & Publish Rev**. Check the green **Rev A** header and print the Bench Card.
2. **Replace a safety card at `ST-01`.** Open **Floor → All → ST-01** and print **Rev B**.
   Switch to **Shift Lead**, choose **Pull Card**, give a reason and confirm. Print the Stop Card,
   remove the old card and confirm the Stop Card is hanging. As **Setup Tech**, choose **Write & Verify New Rev**.
   Add the change note, repeat the checks and publish with immediate hanging on. Check **Rev C**,
   then **Mark Missing Spare** under **Floor Hooks & Spares**. The hooks stay current.
3. **Inspect the October hold at `ST-04`.** Under **Floor → Stop Card**, open `ST-04`.
   The Stop Card is already up. Read the reason and open the Stop Card PDF. Bench Card printing stays locked.
4. **Swap standard paper at `ST-06`.** As **Shift Lead**, open **Handover**. Check the First-Hour Walk
   and Shift Change Strip PDFs and find the new revisions on the strip. Locate the old `ST-06` hook.
   If your demo data labels it Safety, choose **Switch to Setup Tech** for the swap.
   Swap Rev A for Rev B and choose **Confirm Old Card Swapped**. Its spare is already logged under
   **Missing Spares Logged**. The swap leaves the queue even with that spare missing.
5. **Classify `ST-09` and hang the Stop Card at `ST-10`.** Open `ST-09` under **Checks & Swaps**.
   Switch to **Quality** and choose **Mark as Standard Station** for this demo. The draft still needs a bench check.
   Open **Floor → Stop Card → ST-10** as **Shift Lead**. Print the Stop Card, pull the old card and hang the
   Stop Card. Confirm it is hanging and check that the red action strip disappears.
6. **Review the hall.** In **Report**, inspect the weekly equipment counts. Counts from one to four show
   `< 5`. A further count may be hidden to prevent subtraction from revealing a small group.
   As **Hall Admin**, clear both Shift Lead duty boxes to see the printing lock, then restore cover.
   Choose **Run Guardrail Check** and review all seven results. Run `python -B -m app.guardrails`
   from `prototype-ui-ux-update/` for the same checks, including the test PDF with a missing safety clause.
   The static AI and network scan checks source code. It cannot establish runtime isolation.

## Verify

```powershell
python -B -m unittest discover -s prototype-ui-ux-update/tests -t prototype-ui-ux-update -v
python -B -c "import sys; sys.path.insert(0, 'prototype-ui-ux-update'); import runpy; runpy.run_module('app.guardrails', run_name='__main__')" --app-dir prototype-ui-ux-update/app --schema prototype-ui-ux-update/app/schema.sql
```

The HTTP tests use temporary databases and ephemeral loopback ports. They exercise the CLI's
Python network restrictions and PDF text. Browser rendering and physical print quality need separate review.
