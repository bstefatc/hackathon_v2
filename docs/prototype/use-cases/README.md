# Use case diagrams

> **Status: DRAFT by Claude Code at Bohdan's request, 16 December 2026. Not reviewed by the team.** Drawn from the actors in [`requirements.md` §2](../../requirements.md#2-actors-and-responsibilities), the permission table in [§8](../../requirements.md#8-permissions) and what the [prototype](../app/index.html) lets each login do. A proposal file: no stakeholder approved any of these use cases (AGENTS.md rules 2 and 5).

Each diagram shows one login role. A solid green box is the station cards app; a dashed box is work done on paper at the station, with no screen. Amber use cases are built in the prototype for that role, though the requirements give them to the station's responsible role, which nobody logs in as (DQ-02).

| Role | Actor | Diagram |
|---|---|---|
| Seasonal elf | ACT-06 | [01-seasonal-elf.png](01-seasonal-elf.png), [svg](01-seasonal-elf.svg) |
| Halls administrator | ACT-02 | [02-halls-administrator.png](02-halls-administrator.png), [svg](02-halls-administrator.svg) |
| Technician | ACT-04 | [03-technician.png](03-technician.png), [svg](03-technician.svg) |
| Santa | ACT-01 | [04-santa.png](04-santa.png), [svg](04-santa.svg) |
| Hall responsible | ACT-03 | [05-hall-responsible.png](05-hall-responsible.png), [svg](05-hall-responsible.svg) |

All five login roles are drawn. Not drawn as their own diagrams: the roles nobody logs in as, such as the station responsible (ACT-05) and the veteran (ACT-07); they appear as secondary actors.

![Seasonal elf](01-seasonal-elf.png)

![Halls administrator](02-halls-administrator.png)

![Technician](03-technician.png)

![Santa](04-santa.png)

![Hall responsible](05-hall-responsible.png)

To change a diagram, edit `draw.py`, run `python3 draw.py .` in this folder, then re-render the PNGs (2x, headless Chrome screenshot of each SVG).
