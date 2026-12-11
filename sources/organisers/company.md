# North Pole Enterprises: company context

Source: https://stakeholder-chat.vercel.app/company (captured 2026-12-10, verbatim)

Shared context for every challenge in Santa's AI Pod Challenge. Teams receive this file with their challenge brief. Every name, number, system and term in the challenge packets must match this file.

Status: draft · 2026-11-22

On this page: 1. Message from Santa · 2. The company at a glance · 3. How a season works · 4. Organisation and people · 5. Systems landscape · 6. Policies and constraints that apply everywhere · 7. What everyone already complains about · 8. Season 2025 in numbers (last year) · 9. Glossary

## 1. Message from Santa

Team,

People think we run on magic. We run on letters, spreadsheets, a registry older than most of our engineers, and the goodwill of twenty-three thousand elves who stay late every December.

Every year the Night arrives on time. Every year it costs us a little more to make that happen, and every January we promise each other that next year will be different. Last season 1.4 million gifts went to the wrong child or didn't arrive at all. That is not a rounding error to the family who got it.

I'm not asking you for an app. I'm asking you to understand one of our problems better than we do, and to show me something that actually helps.

Santa

## 2. The company at a glance

North Pole Enterprises (NPE) is a seasonal manufacturing, logistics and family-services organisation. Families register their children for the Nice List Programme; NPE collects the children's wishes, makes or buys the gifts, and delivers them on a single night, 24 December, across 46 countries.

| Fact | Value | Confidence |
|---|---|---|
| Registered children (Season 2025) | 52 million in 31 million households | Official (LISTA) |
| Countries served | 46, in 9 delivery regions | Official |
| Wish items received per season | ~68 million (1.3 per child) | Estimate: Letters Office and the Wishlist app count differently |
| Gifts delivered on the Night | ~50 million | Official (Sleigh Operations) |
| Gifts wrong, damaged or missing | ~1.4 million (2.1%) | Disputed: Family Relations says it's higher, Logistics says lower |
| Gifts made in-house / bought from suppliers | 45% / 55% (by unit) | Estimate (Finance) |
| Catalogue items (SKUs) | ~18,000 active | Official (GIFTBOOK), but around 3,000 are duplicates or retired |
| Permanent elves | ~14,000 | Official (ElfHR) |
| Seasonal elves (October–December) | ~9,500, of whom ~40% are new each year | Official |
| Suppliers | ~340 active | Official (Ledger) |
| Operating budget | €2.4 billion a year, 70% of it spent September–December | Official (Finance) |
| IT department | 38 people, 4 of them on a seasonal contract | Official |

## 3. How a season works

| When | What happens |
|---|---|
| January–February | Returns and "wrong gift" complaints; season retrospective; budget for next season |
| March–August | Catalogue update; evergreen production (books, wooden toys, plush); supplier contracts |
| 1 September | Wish season opens: the Wishlist app and the Letters Office start accepting wishes |
| October | Seasonal elves start; production ramps up to three shifts |
| 15 November | Catalogue freeze: no new items in GIFTBOOK |
| 10 December | Wish cut-off: wishes received later are "best effort" |
| 15 December | Production freeze: halls stop starting new items, finish what's open |
| 18–22 December | Gifts move from the Central Depot to 7 regional hubs; sleighs are loaded |
| 24 December | The Night: delivery in waves, one wave per time zone band |
| 26 December–15 January | Complaints, replacements, returns |

Story time: the hackathon week is the peak. It's about ten days to the Night, the wish cut-off has passed, and every department is at full stretch. Santa wants to see real progress, but nothing may disrupt this season's operations.

## 4. Organisation and people

All characters are fictional. The packets give the relevant people a full persona; these are the names to keep consistent.

| Person | Role | Owns |
|---|---|---|
| Santa | Chief Executive | The promise to families; final say on priorities |
| Mrs. Claus | Chief Operating Officer | Day-to-day operations across all departments; the season plan |
| Edwin Ledgerwood | Chief Financial Officer | Budget, purchasing approvals, supplier payments |
| Ilsa Featherquill | Head of the Letters Office | Wish intake: letters, email, the Wishlist app, partner channels |
| Bram Tinselwood | Chief Elf of the Workshops | The six production halls, shift planning, make-vs-buy input |
| Greta Nordberg | Head of Inventory and Procurement | The Central Depot, suppliers, stock levels |
| Captain Oskar Frostvik | Head of Sleigh Operations | Hubs, loading, route plans, the fleet, the Night itself |
| Wren Holloway | Head of Family Relations | Parent enquiries, complaints, replacements |
| Tove Ambersmith | Head of Quality | Product safety, inspections, recalls |
| Saga Mistel | Head of Elf People | Hiring, seasonal onboarding, rosters, the Works Council relationship |
| Pip Kettleby | Head of IT | All systems below, vendors, IT security |
| Juno Brightwater | Data and Reporting Lead | The reporting team (3 people), nightly exports, the weekly season report |
| Helga Vinter | Data Protection Officer | The Children's Data Charter, approvals for any new use of family data |
| The Elf Works Council | Elected employee body | Must be consulted on anything that changes how elves' work is measured or scheduled |

Departments report to Mrs. Claus, except Finance, IT and Data Protection, which report to Santa.

## 5. Systems landscape

There is no shared child, wish or gift identifier across these systems. Each one has its own.

| System | Used for | Built | Owner | Notes |
|---|---|---|---|---|
| LISTA | The Nice List registry: households, children, consent, Behaviour Standing, the final wish record | 1998, in-house; green-screen terminal plus a web front end added in 2012 | IT | System of record. Two people fully understand it; one retires in March |
| Wishlist app | Families submit and edit wishes (web and mobile) | 2019, built by an external vendor | Letters Office | Sends wishes to LISTA in a nightly file. Free text plus an optional catalogue search |
| Letters Office scanning station | Paper letters are scanned, read by OCR, then retyped into LISTA by seasonal elves | 2011 | Letters Office | OCR handles print well and handwriting badly; drawings are ignored |
| Partner inbox | Wishes from schools, charities and retail partners, as spreadsheets and emails | No system: a shared mailbox | Letters Office | 60+ partners, each with its own format |
| GIFTBOOK | The gift catalogue (product master): items, age bands, safety notes, make or buy | 2008, a desktop database plus spreadsheets | Merchandising (inside Procurement) | Item names differ from what children write and from supplier names |
| FORGE | Workshop production planning: orders per hall, capacity, materials | 2006, desktop client plus SQL database | Workshops | Each hall also keeps its own spreadsheet "because FORGE is always behind" |
| StockKeeper | Warehouse stock at the Central Depot | 2014, licensed product | Inventory | The 7 regional hubs track stock in spreadsheets |
| Ledger | Finance and purchasing (an off-the-shelf ERP) | 2017 | Finance | The only system with reliable supplier data |
| Compass | Route planning for the Night | 2009, in-house | Sleigh Operations | Takes a gift manifest per hub; replanning a region takes about 4 hours |
| Aurora Met feed | Weather forecasts for the delivery regions | External service | Sleigh Operations | Hourly; arrives as files |
| Family Help Desk | Parent enquiries and complaints (tickets, email, chat) | 2020, a SaaS helpdesk | Family Relations | Knowledge base last fully updated in 2021 |
| ElfHR | Employee records, seasonal hiring, rosters | 2016, licensed product | Elf People | Rosters are exported to the halls as PDFs |
| The Hollow | Internal wiki | 2013 | IT | ~9,000 pages; nobody knows which are current |

How data moves: mostly nightly batch files and people re-keying data between systems. Juno's team builds the weekly season report by hand from exports of LISTA, FORGE, StockKeeper and the Family Help Desk; it takes two people about two days a week from October to December.

## 6. Policies and constraints that apply everywhere

- **The Children's Data Charter.** NPE collects only what it needs to deliver a gift, with a parent's consent, and keeps it for no longer than two seasons. A child's wishes, letters and Behaviour Standing are sensitive. Any new use of family data, including sending it to an external service, needs Helga Vinter's written approval. Data stays in the North Pole data centre unless she approves otherwise.
- **Behaviour Standing** (the Nice List status) is the most sensitive field NPE holds. Only a small, named group may see it, and it's never shown to families as a score.
- **The Works Council agreement.** Nothing may track or rank individual elves' productivity. Team-level and hall-level measures are fine. Any change to how shifts are scheduled must be consulted on first.
- **Safety first.** No gift leaves the Depot without a Quality release for its batch. Recalls override every other priority.
- **The season freeze.** From 1 December, no change goes live in LISTA, FORGE, StockKeeper or Compass without Pip Kettleby's and Mrs. Claus's sign-off. Anything new must run alongside these systems, not replace them, until after the season.
- **Budget.** New spending over €50,000 needs Edwin Ledgerwood's approval; over €500,000 needs Santa's.

## 7. What everyone already complains about

These are cross-cutting symptoms that come up in every department. Each challenge picks up some of them in more depth.

- "I can't see what's happening until it's too late." Status comes from the weekly report, and by then it's a week old.
- "We type the same thing in three times." Wishes, orders and stock are re-keyed between systems.
- "The same child, gift or toy has a different name in every system."
- "Only Margit knows how that works." Critical knowledge lives in a few long-serving elves.
- "Every October we train 4,000 new elves from scratch, and every December they still ask the same questions."
- "January is a disaster." Complaints and replacements peak just as the seasonal staff leave.

## 8. Season 2025 in numbers (last year)

| What happened | Number | Source |
|---|---|---|
| Wish items received | 67.8 million | Letters Office (counts each line of a letter as one item) |
| Wishes that could not be matched to a catalogue item without manual work | ~11% | Letters Office estimate |
| Wishes changed by families after submission | ~6 million changes | Wishlist app |
| Gifts wrong, damaged or missing on delivery | ~1.4 million | Family Help Desk tickets plus Logistics reports, not reconciled |
| Items that ran out before production freeze | 214 SKUs, including the season's most-wished toy (the Glowbot) | Inventory |
| Overtime hours in the halls, 1–15 December | 410,000 | ElfHR |
| Parent contacts to Family Relations, 1 December–15 January | 1.9 million | Family Help Desk |
| Contacts that were "where is my child's wish?" questions | ~35% | Family Relations estimate |
| A storm in delivery region 6 on the Night | 3.2 million gifts delivered 2–5 hours late | Sleigh Operations |
| Seasonal elves who said onboarding prepared them "well" | 38% | Exit survey |

## 9. Glossary

| Term | Meaning |
|---|---|
| Household | A registered family; the unit of consent and delivery address |
| Wish | One request from one child, from any channel. One letter can hold several wishes |
| Catalogue Desk | The Letters Office team that handles wish items that can't be matched to the catalogue on entry |
| Wish item | One gift named in a wish; what gets matched to the catalogue |
| Final wish | The wish record in LISTA that production and delivery use after the cut-off |
| Substitution | Delivering a different item from the one wished for (out of stock, unsafe for the age, unclear wish). Today it's decided by hand |
| Behaviour Standing | The Nice List status. Sensitive (see section 6) |
| Catalogue item / SKU | An item in GIFTBOOK |
| Make or buy | Whether an item is made in the halls or bought from a supplier |
| Hall | One of six production halls: Woodcraft, Textiles, Electronics, Books & Games, Assembly & Wrapping, Repair & Refurbish |
| Central Depot | The main warehouse at the North Pole |
| Hub | One of 7 regional hubs where sleighs are loaded |
| Manifest | The list of gifts loaded on one sleigh for one wave |
| Wave | A delivery run for one time zone band on the Night |
| The Night | 24 December |
| Cut-off / freeze | Dates after which wishes, the catalogue or production stop changing (section 3) |
| Seasonal elf | A temporary employee hired for October–December |
| Family Relations | The customer support department, for parents |
