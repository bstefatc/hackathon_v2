-- Card replacement on the factory floor: database schema (SQLite)
--
-- Status: draft by Claude Code for the team, 14 December 2026, simplified the same day to the
-- team's chain and mockups. Not reviewed by the team. Nothing here is adopted; see
-- docs/decisions.md for team decisions.
--
-- Updated 15 December 2026 by Claude Code to match docs/prototype/app (not reviewed by the team):
-- workers replace positions, station languages come from the workers, card and guide text per
-- language, and the station guide (problem 2) with its hall-and-month counts.
--
-- Chain: hall -> station -> worker, station -> board -> card -> responsible,
-- and station -> guide question.
-- There is one factory, so it has no table (removed on 14 December 2026 at the team's request).
--
-- Flow (one card's status):
--   1. The mechanic changes a board at a station,
--      hangs a STOP card at every position there,
--      files the request (hall, station, board)  -> that board's cards at that station
--                                                   become 'needs_update'           (bell)
--   2. The responsible updates the digital card  -> revision + 1, 'needs_replacement' (bell)
--   3. Paper card replaced at the station, someone
--      confirms it by hand                       -> 'current', the bell disappears
--
-- 'needs_update' means a STOP card ("do not guess, ask <role>") hangs in place of the old
-- card on every station; the request is not saved without that tick. A wrong card on a
-- soldering station is "the time somebody gets hurt" (HAL-51, a reaction, not an approval).
-- Simplified on 15 December 2026 (Bohdan with Claude Code, not reviewed): the separate
-- interim-card step for hazardous stations (interim_up, hazard) and review dates are gone.
--
-- Near-miss notes keep the card, the month and the text: no author, no shift, no time of
-- day, so a note cannot identify anyone by shift timing and station (EIR-14). Only the
-- station's role reads them; counts leave only by hall and month.
--
-- A bell on a station = its cards that are not 'current'. A bell on a hall = its open
-- change requests.
--
-- Responsible is a role, not a named elf: Eira Lund accepted cards as "equipment, not elves"
-- provided the owner is a role (EIR-14). Described as a team decision of 14 December 2026,
-- but not yet recorded in docs/decisions.md.
--
-- Workers carry an ID, years of experience and the language they read; never a name. Two
-- stated conditions bear on this and are not met by an invented demo: Saga Mistel would not
-- want Elf People to record which elf speaks which language (SAG-36), and Eira Lund said an
-- elf's prior seasons in front of a lead is not approved by default (EIR-11, group round).
--
-- Languages: a station's cards and guide come in English (the working language, always) and
-- every language its workers read (view station_language). A text with no stored translation
-- reads as the machine translation of the English; in the prototype that is a copy of it.
--
-- The "Working as" roles in the prototype (Santa, setup technician, halls administrator, hall
-- responsible) are a demo switch with no sign-in, so they have no table here.
--
-- Load: sqlite3 npe.db < docs/prototype/domain-schema.sql
-- Picture: docs/prototype/domain-schema.png

PRAGMA foreign_keys = ON;

CREATE TABLE hall (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE                 -- Electronics, Woodcraft, Textiles, ...
);

CREATE TABLE responsible (
    id   INTEGER PRIMARY KEY,
    role TEXT NOT NULL UNIQUE                 -- setup technician, shift lead; no person's name (EIR-14)
);

CREATE TABLE station (
    id             INTEGER PRIMARY KEY,
    hall_id        INTEGER NOT NULL REFERENCES hall(id),
    name           TEXT NOT NULL,             -- Soldering, Flashing, Testing, ...
    responsible_id INTEGER REFERENCES responsible(id),   -- NULL = nobody named (P-06)
    UNIQUE (hall_id, name)
);

CREATE TABLE language (
    code TEXT PRIMARY KEY,                    -- en, pl, uk, fr
    name TEXT NOT NULL UNIQUE                 -- English, Polski, Українська, Français
);

-- One worker per workplace at a station. No name is stored (see the header).
CREATE TABLE worker (
    id               INTEGER PRIMARY KEY,
    code             TEXT NOT NULL UNIQUE,    -- ELF-1001
    station_id       INTEGER NOT NULL REFERENCES station(id),
    years_experience INTEGER NOT NULL CHECK (years_experience >= 0),
    language         TEXT NOT NULL REFERENCES language(code)
);

CREATE TABLE board (
    id   INTEGER PRIMARY KEY,
    code TEXT NOT NULL UNIQUE,                -- EL-01
    name TEXT NOT NULL                        -- Controller
);

CREATE TABLE card (
    id         INTEGER PRIMARY KEY,
    code       TEXT NOT NULL UNIQUE,          -- K-014
    station_id INTEGER NOT NULL REFERENCES station(id),
    board_id   INTEGER NOT NULL REFERENCES board(id),
    title      TEXT NOT NULL,                 -- in English: Solder the connector
    revision   INTEGER NOT NULL DEFAULT 1 CHECK (revision >= 1),
    status     TEXT NOT NULL DEFAULT 'current'
               CHECK (status IN ('current', 'needs_update', 'needs_replacement')),
    sample_image TEXT                         -- path to the "Sample" picture
);

-- Card title and steps per language; English is the source. Steps as numbered lines. A station
-- language with no row here shows the machine translation of the English (a copy, for now).
CREATE TABLE card_text (
    card_id  INTEGER NOT NULL REFERENCES card(id) ON DELETE CASCADE,
    language TEXT NOT NULL REFERENCES language(code),
    title    TEXT NOT NULL,
    steps    TEXT NOT NULL,
    PRIMARY KEY (card_id, language)
);

-- Step 1: a request to change a board at one station (since 15 December 2026; before, it
-- flagged the board's cards on every station).
CREATE TABLE change_request (
    id         INTEGER PRIMARY KEY,
    station_id INTEGER NOT NULL REFERENCES station(id),
    board_id   INTEGER NOT NULL REFERENCES board(id),
    reason     TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

-- "Change history": every status change of a card, written by the triggers below.
CREATE TABLE card_history (
    id                INTEGER PRIMARY KEY,
    card_id           INTEGER NOT NULL REFERENCES card(id) ON DELETE CASCADE,
    revision          INTEGER NOT NULL,
    status            TEXT NOT NULL,              -- a card status
    change_request_id INTEGER REFERENCES change_request(id),
    at                TEXT NOT NULL DEFAULT (datetime('now'))
);

-- Near misses at a station. No author, no shift, no timestamp: month only (EIR-14).
CREATE TABLE near_miss_note (
    id      INTEGER PRIMARY KEY,
    card_id INTEGER NOT NULL REFERENCES card(id) ON DELETE CASCADE,
    month   TEXT NOT NULL DEFAULT (strftime('%Y-%m', 'now'))
            CHECK (month GLOB '[0-9][0-9][0-9][0-9]-[0-1][0-9]'),
    text    TEXT NOT NULL CHECK (length(text) >= 10),
    handled INTEGER NOT NULL DEFAULT 0 CHECK (handled IN (0, 1))   -- the station's role has dealt with it
);

-- Station guide (problem 2, repeat interruptions): one binder of questions and answers per
-- station. A question is open (no answer), closed (answered, not printed) or printed (in the
-- binder). The question and answer are kept in English; a question recorded in another
-- language keeps that wording as its translation. Who asked, when and on which shift is not
-- stored; the veteran who checked an answer is a role, not a name.
CREATE TABLE guide_question (
    id              INTEGER PRIMARY KEY,
    station_id      INTEGER NOT NULL REFERENCES station(id),
    topic           TEXT NOT NULL CHECK (topic IN
                    ('Places and materials', 'How the work goes', 'When something is wrong')),  -- English only
    question        TEXT NOT NULL,            -- English
    answer          TEXT,                     -- English; NULL while open
    state           TEXT NOT NULL DEFAULT 'open' CHECK (state IN ('open', 'closed', 'printed')),
    checked_by_role TEXT,                     -- setup technician, shift lead; no name
    checked_at      TEXT,                     -- date the answer was checked or confirmed
    CHECK ((state = 'open') = (answer IS NULL))
);

-- A question or answer corrected in a station language. Without a row, the sheet prints the
-- machine translation of the English.
CREATE TABLE guide_question_text (
    question_id INTEGER NOT NULL REFERENCES guide_question(id) ON DELETE CASCADE,
    language    TEXT NOT NULL REFERENCES language(code) CHECK (language <> 'en'),
    question    TEXT,
    answer      TEXT,
    PRIMARY KEY (question_id, language)
);

-- When the hall's responsible searches the binder for a newcomer: a question found in print
-- counts as 'repeat', a new one as 'new'. Hall and month only: no station, asker, shift or time.
CREATE TABLE guide_ask_count (
    hall_id INTEGER NOT NULL REFERENCES hall(id),
    month   TEXT NOT NULL CHECK (month GLOB '[0-9][0-9][0-9][0-9]-[0-1][0-9]'),
    new     INTEGER NOT NULL DEFAULT 0,
    repeat  INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (hall_id, month)
);

-- The January review at a station: what the veteran said changed, is missing or is wrong.
-- One talk per station and season; the veteran writes nothing and is not named.
CREATE TABLE guide_review_talk (
    station_id INTEGER NOT NULL REFERENCES station(id),
    season     TEXT NOT NULL,                 -- 2026 = the season starting in September 2026
    changed    TEXT,
    missing    TEXT,
    wrong      TEXT,
    PRIMARY KEY (station_id, season)
);

-- 1. A change request puts that board's cards at that station into 'needs_update'.
CREATE TRIGGER request_outdates_cards
AFTER INSERT ON change_request
BEGIN
    UPDATE card SET status = 'needs_update'
     WHERE board_id = NEW.board_id AND station_id = NEW.station_id;
    INSERT INTO card_history (card_id, revision, status, change_request_id)
    SELECT id, revision, 'needs_update', NEW.id FROM card
     WHERE board_id = NEW.board_id AND station_id = NEW.station_id;
END;

-- 2. The responsible saves a new revision: the paper card must now be replaced.
CREATE TRIGGER new_revision_needs_replacement
AFTER UPDATE OF revision ON card
WHEN NEW.revision > OLD.revision
BEGIN
    UPDATE card SET status = 'needs_replacement' WHERE id = NEW.id;
    INSERT INTO card_history (card_id, revision, status) VALUES (NEW.id, NEW.revision, 'needs_replacement');
END;

-- 3. Manual confirmation: only a replaced card may go back to 'current'.
CREATE TRIGGER confirm_only_after_update
BEFORE UPDATE OF status ON card
WHEN NEW.status = 'current' AND OLD.status = 'needs_update'
BEGIN
    SELECT RAISE(ABORT, 'update the digital card before confirming the paper replacement');
END;

CREATE TRIGGER log_replacement
AFTER UPDATE OF status ON card
WHEN NEW.status = 'current' AND OLD.status = 'needs_replacement'
BEGIN
    INSERT INTO card_history (card_id, revision, status) VALUES (NEW.id, NEW.revision, 'current');
END;

-- The languages a station's cards and guide come in: English, and every language its workers read.
CREATE VIEW station_language AS
SELECT s.id AS station_id, 'en' AS language FROM station s
UNION
SELECT w.station_id, w.language FROM worker w;

-- Bells and tile counts. Red bell: cards not 'current'. Yellow bell: open guide questions.
CREATE VIEW station_tile AS
SELECT s.id AS station_id, s.hall_id, s.name AS station, r.role AS responsible,
       (SELECT COUNT(*) FROM worker w WHERE w.station_id = s.id) AS workers,
       (SELECT COUNT(*) FROM card c WHERE c.station_id = s.id) AS cards,
       (SELECT COUNT(*) FROM card c WHERE c.station_id = s.id AND c.status <> 'current') AS bell,
       (SELECT COUNT(*) FROM guide_question q WHERE q.station_id = s.id AND q.state = 'open') AS yellow_bell,
       (SELECT COUNT(*) FROM near_miss_note n JOIN card c ON c.id = n.card_id
         WHERE c.station_id = s.id AND n.handled = 0) AS open_notes
FROM station s LEFT JOIN responsible r ON r.id = s.responsible_id;

-- A request is open while any card it flagged is not current.
CREATE VIEW hall_tile AS
SELECT h.id AS hall_id, h.name AS hall,
       (SELECT COUNT(DISTINCT cr.id) FROM change_request cr
          JOIN card c ON c.board_id = cr.board_id AND c.station_id = cr.station_id
          JOIN station s ON s.id = c.station_id
         WHERE s.hall_id = h.id AND c.status <> 'current') AS bell,
       (SELECT COUNT(*) FROM guide_question q JOIN station s ON s.id = q.station_id
         WHERE s.hall_id = h.id AND q.state = 'open') AS yellow_bell
FROM hall h;

-- The only report that leaves the tool: hall and month (EIR-21). No bench, shift or elf.
CREATE VIEW hall_month_notes AS
SELECT h.name AS hall, n.month, COUNT(*) AS notes
FROM near_miss_note n
JOIN card c ON c.id = n.card_id
JOIN station s ON s.id = c.station_id
JOIN hall h ON h.id = s.hall_id
GROUP BY h.id, n.month;
