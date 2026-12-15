-- Card replacement on the factory floor: database schema (SQLite)
--
-- Status: draft by Claude Code for the team, 14 December 2026, simplified the same day to the
-- team's chain and mockups. Updated 15 December 2026 to the app's checks for priority 1
-- (R1-08, R1-16, R1-24 in priority_1/business_requirements.md). Not reviewed by the team.
-- Nothing here is adopted; see proposals/README.md for team decisions.
--
-- Chain: hall -> station -> position, and station -> board -> card -> responsible.
-- There is one factory, so it has no table (removed on 14 December 2026 at the team's request).
--
-- Flow (one card's status):
--   1. A change request for a board arrives      -> its cards become 'needs_update'   (bell)
--   2. The responsible updates the digital card  -> revision + 1, 'needs_replacement' (bell)
--   3. Paper card replaced at the station, someone
--      confirms it by hand                       -> 'current', the bell disappears
--
-- On a hazardous station, step 1 also needs the old card down at once and an interim
-- "do not guess, ask <role>" card up (interim_up = 1), confirmed by hand. A wrong card on a
-- soldering station is "the time somebody gets hurt" (HAL-51, a reaction, not an approval).
-- No new revision is written there until the interim card is up, and no station without a
-- responsible role can leave 'needs_update' (triggers interim_before_revision, no_role_no_revision).
--
-- Each translation of a revision waits for a reader who knows the language and the station,
-- with the dated original beside it (card.rev_date, card_text.checked_on; SAG-36). An
-- unchecked translation is not printed.
--
-- Every card has a review date (review_due). A review that finds nothing wrong renews it
-- without a new revision; a new revision renews it too. Six months is the demo's guess.
--
-- Near-miss notes keep the card, the month and the text: no author, no shift, no time of
-- day, so a note cannot identify anyone by shift timing and station (EIR-14). Only the
-- station's role reads them; counts leave only by hall and month.
--
-- A bell on a station = its cards that are not 'current'. A bell on a hall = its open
-- change requests. "interim_missing" = hazardous cards still without an interim card.
--
-- Responsible is a role, not a named elf: Eira Lund accepted cards as "equipment, not elves"
-- provided the owner is a role (EIR-14). Team decision of 14 December 2026, recorded in
-- proposals/README.md.
--
-- Load: sqlite3 npe.db < prototype/domain-schema.sql
-- Picture: prototype/domain-schema.png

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
    name           TEXT NOT NULL,             -- Паяння, Прошивання, Тестування, ...
    responsible_id INTEGER REFERENCES responsible(id),   -- NULL = nobody named (P-06)
    hazard         INTEGER NOT NULL DEFAULT 0 CHECK (hazard IN (0, 1)),  -- hot tools, blades, machines (brief §8)
    UNIQUE (hall_id, name)
);

CREATE TABLE position (
    id         INTEGER PRIMARY KEY,
    station_id INTEGER NOT NULL REFERENCES station(id),
    name       TEXT NOT NULL,                 -- bench 1, bench 2
    UNIQUE (station_id, name)
);

CREATE TABLE board (
    id   INTEGER PRIMARY KEY,
    code TEXT NOT NULL UNIQUE,                -- EL-01
    name TEXT NOT NULL                        -- Контролер
);

CREATE TABLE card (
    id         INTEGER PRIMARY KEY,
    code       TEXT NOT NULL UNIQUE,          -- K-014
    station_id INTEGER NOT NULL REFERENCES station(id),
    board_id   INTEGER NOT NULL REFERENCES board(id),
    title      TEXT NOT NULL,                 -- Паяння роз'єму
    revision   INTEGER NOT NULL DEFAULT 1 CHECK (revision >= 1),
    status     TEXT NOT NULL DEFAULT 'current'
               CHECK (status IN ('current', 'needs_update', 'needs_replacement')),
    interim_up INTEGER NOT NULL DEFAULT 0 CHECK (interim_up IN (0, 1)),  -- interim card hangs instead of the old one
    review_due TEXT NOT NULL DEFAULT (date('now', '+6 months')),          -- next check against the station
    rev_date   TEXT NOT NULL DEFAULT (date('now')),                       -- when this revision was written: the dated original
    sample_image TEXT                         -- path to the "Зразок" picture
);

-- Instruction text per language (Українська, English, Polski). Steps as numbered lines.
CREATE TABLE card_text (
    card_id  INTEGER NOT NULL REFERENCES card(id) ON DELETE CASCADE,
    language TEXT NOT NULL,                   -- uk, en, pl
    steps    TEXT NOT NULL,
    checked_on TEXT,                          -- date a reader checked this translation of this revision; NULL = unchecked. Unused for 'uk'
    PRIMARY KEY (card_id, language)
);

-- Step 1: a request to change a board.
CREATE TABLE change_request (
    id         INTEGER PRIMARY KEY,
    board_id   INTEGER NOT NULL REFERENCES board(id),
    reason     TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

-- "Історія змін": every status change of a card, written by the triggers below.
CREATE TABLE card_history (
    id                INTEGER PRIMARY KEY,
    card_id           INTEGER NOT NULL REFERENCES card(id) ON DELETE CASCADE,
    revision          INTEGER NOT NULL,
    status            TEXT NOT NULL,              -- a card status, 'interim_up', 'reviewed' or 'translation_checked'
    language          TEXT,                       -- for 'translation_checked' only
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

-- 1. A change request puts every card for that board into 'needs_update'.
CREATE TRIGGER request_outdates_cards
AFTER INSERT ON change_request
BEGIN
    UPDATE card SET status = 'needs_update' WHERE board_id = NEW.board_id;
    INSERT INTO card_history (card_id, revision, status, change_request_id)
    SELECT id, revision, 'needs_update', NEW.id FROM card WHERE board_id = NEW.board_id;
END;

-- 2. The responsible saves a new revision: the paper card must now be replaced,
--    and every translation waits for its reader again.
CREATE TRIGGER no_role_no_revision
BEFORE UPDATE OF revision ON card
WHEN NEW.revision > OLD.revision
 AND (SELECT responsible_id FROM station WHERE id = NEW.station_id) IS NULL
BEGIN
    SELECT RAISE(ABORT, 'no responsible role at this station: the card stays needs_update');
END;

CREATE TRIGGER interim_before_revision
BEFORE UPDATE OF revision ON card
WHEN NEW.revision > OLD.revision AND OLD.status = 'needs_update' AND OLD.interim_up = 0
 AND (SELECT hazard FROM station WHERE id = NEW.station_id) = 1
BEGIN
    SELECT RAISE(ABORT, 'hazardous station: hang the interim card before writing the new revision');
END;

CREATE TRIGGER new_revision_needs_replacement
AFTER UPDATE OF revision ON card
WHEN NEW.revision > OLD.revision
BEGIN
    UPDATE card SET status = 'needs_replacement', review_due = date('now', '+6 months'), rev_date = date('now') WHERE id = NEW.id;
    UPDATE card_text SET checked_on = NULL WHERE card_id = NEW.id;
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
    UPDATE card SET interim_up = 0 WHERE id = NEW.id;   -- the new card replaces the interim one
    INSERT INTO card_history (card_id, revision, status) VALUES (NEW.id, NEW.revision, 'current');
END;

-- Interim card hung on a hazardous station (confirmed by hand).
CREATE TRIGGER log_interim
AFTER UPDATE OF interim_up ON card
WHEN NEW.interim_up = 1 AND OLD.interim_up = 0
BEGIN
    INSERT INTO card_history (card_id, revision, status) VALUES (NEW.id, NEW.revision, 'interim_up');
END;

-- Review with nothing wrong: only a current card, and the revision stays.
CREATE TRIGGER log_review
AFTER UPDATE OF review_due ON card
WHEN NEW.review_due > OLD.review_due AND NEW.revision = OLD.revision
     AND OLD.status = 'current' AND NEW.status = 'current'
BEGIN
    INSERT INTO card_history (card_id, revision, status) VALUES (NEW.id, NEW.revision, 'reviewed');
END;

-- A reader checked a translation against the dated original.
CREATE TRIGGER log_translation_checked
AFTER UPDATE OF checked_on ON card_text
WHEN NEW.checked_on IS NOT NULL AND OLD.checked_on IS NULL
BEGIN
    INSERT INTO card_history (card_id, revision, status, language)
    SELECT NEW.card_id, revision, 'translation_checked', NEW.language FROM card WHERE id = NEW.card_id;
END;

-- Bells and tile counts.
CREATE VIEW station_tile AS
SELECT s.id AS station_id, s.hall_id, s.name AS station, r.role AS responsible,
       (SELECT COUNT(*) FROM position p WHERE p.station_id = s.id) AS positions,
       (SELECT COUNT(*) FROM card c WHERE c.station_id = s.id) AS cards,
       (SELECT COUNT(*) FROM card c WHERE c.station_id = s.id AND c.status <> 'current') AS bell,
       (SELECT COUNT(*) FROM card c WHERE c.station_id = s.id AND s.hazard = 1
          AND c.status = 'needs_update' AND c.interim_up = 0) AS interim_missing,
       (SELECT COUNT(*) FROM card c WHERE c.station_id = s.id
          AND c.status = 'current' AND c.review_due < date('now')) AS review_overdue,
       (SELECT COUNT(*) FROM near_miss_note n JOIN card c ON c.id = n.card_id
         WHERE c.station_id = s.id AND n.handled = 0) AS open_notes
FROM station s LEFT JOIN responsible r ON r.id = s.responsible_id;

-- A request is open while any card it flagged in this hall is not current.
CREATE VIEW hall_tile AS
SELECT h.id AS hall_id, h.name AS hall,
       (SELECT COUNT(DISTINCT cr.id) FROM change_request cr
          JOIN card c ON c.board_id = cr.board_id
          JOIN station s ON s.id = c.station_id
         WHERE s.hall_id = h.id AND c.status <> 'current') AS bell,
       (SELECT COALESCE(SUM(t.interim_missing), 0) FROM station_tile t WHERE t.hall_id = h.id) AS interim_missing
FROM hall h;

-- The only report that leaves the tool: hall and month (EIR-21). No bench, shift or elf.
CREATE VIEW hall_month_notes AS
SELECT h.name AS hall, n.month, COUNT(*) AS notes
FROM near_miss_note n
JOIN card c ON c.id = n.card_id
JOIN station s ON s.id = c.station_id
JOIN hall h ON h.id = s.hall_id
GROUP BY h.id, n.month;
