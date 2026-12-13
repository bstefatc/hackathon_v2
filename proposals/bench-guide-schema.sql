-- Bench Guide (Zero-Runtime-AI) Core Relational Schema
-- Single-hall SQLite 3.37+ STRICT database with zero elf / employee / personal-tracking tables.
-- Status: Draft schema aligned with proposals/gate-1-bench-guide-zero-runtime-ai.md (13 Dec 2026).

PRAGMA foreign_keys = ON;

-- A. Locations, roles, controlled sources and versions

CREATE TABLE hall (
    h INTEGER PRIMARY KEY CHECK (h = 1),
    code TEXT NOT NULL UNIQUE
) STRICT;

CREATE TABLE role (
    r TEXT PRIMARY KEY,
    h INTEGER NOT NULL REFERENCES hall(h)
) STRICT;

CREATE TABLE station (
    s TEXT PRIMARY KEY,
    h INTEGER NOT NULL REFERENCES hall(h),
    epoch INTEGER NOT NULL DEFAULT 0,
    held INTEGER NOT NULL DEFAULT 1 CHECK (held IN (0, 1))
) STRICT;

CREATE TABLE spot (
    s TEXT REFERENCES station(s),
    p TEXT,
    PRIMARY KEY (s, p)
) STRICT;

CREATE TABLE station_safety_block (
    s TEXT REFERENCES station(s),
    b INTEGER,
    approved_copy TEXT NOT NULL,
    policy_rev TEXT NOT NULL,
    PRIMARY KEY (s, b)
) STRICT;

CREATE TABLE source_document (
    d TEXT PRIMARY KEY,
    kind TEXT NOT NULL CHECK (kind IN ('BENCH', 'SLIDE', 'WIKI', 'NOTICE')),
    ref TEXT NOT NULL,
    rev TEXT NOT NULL,
    UNIQUE (kind, ref, rev)
) STRICT;

CREATE TABLE topic (
    subject TEXT PRIMARY KEY,
    mode TEXT NOT NULL CHECK (mode IN ('LOCATE', 'SHOW', 'ASK')),
    UNIQUE (subject, mode)
) STRICT;

CREATE TABLE source_fact (
    d TEXT REFERENCES source_document(d),
    s TEXT,
    subject TEXT REFERENCES topic(subject),
    p TEXT NOT NULL,
    PRIMARY KEY (d, s, subject, p),
    FOREIGN KEY (s, p) REFERENCES spot(s, p)
) STRICT;

CREATE TABLE card (
    s TEXT REFERENCES station(s),
    c TEXT,
    PRIMARY KEY (s, c)
) STRICT;

CREATE TABLE card_version (
    s TEXT,
    c TEXT,
    v INTEGER,
    b INTEGER NOT NULL,
    d TEXT NOT NULL REFERENCES source_document(d),
    mode TEXT NOT NULL CHECK (mode IN ('LOCATE', 'SHOW', 'ASK')),
    subject TEXT NOT NULL,
    place TEXT,
    verified_week TEXT NOT NULL,
    expires_on TEXT NOT NULL,
    owner TEXT NOT NULL REFERENCES role(r),
    PRIMARY KEY (s, c, v),
    UNIQUE (s, c, v, b),
    FOREIGN KEY (s, c) REFERENCES card(s, c),
    FOREIGN KEY (s, b) REFERENCES station_safety_block(s, b),
    FOREIGN KEY (subject, mode) REFERENCES topic(subject, mode),
    FOREIGN KEY (s, place) REFERENCES spot(s, p),
    FOREIGN KEY (d, s, subject, place) REFERENCES source_fact(d, s, subject, p),
    CHECK ((mode = 'LOCATE') = (place IS NOT NULL))
) STRICT;

CREATE TABLE card_translation (
    s TEXT NOT NULL,
    c TEXT NOT NULL,
    v INTEGER NOT NULL,
    lang TEXT NOT NULL CHECK (lang <> '' AND lang <> 'en'),
    english_sha256 TEXT NOT NULL CHECK (length(english_sha256) = 64),
    translated_copy TEXT NOT NULL,
    dated_original_ref TEXT NOT NULL,
    reader_role TEXT NOT NULL REFERENCES role(r),
    verified_week TEXT NOT NULL,
    PRIMARY KEY (s, c, v, lang),
    FOREIGN KEY (s, c, v) REFERENCES card_version(s, c, v)
) STRICT;

-- B. Editions and returner history

CREATE TABLE edition (
    s TEXT REFERENCES station(s),
    e INTEGER,
    b INTEGER NOT NULL,
    season INTEGER NOT NULL,
    epoch INTEGER NOT NULL,
    help_role TEXT NOT NULL REFERENCES role(r),
    help_spot TEXT NOT NULL,
    manifest TEXT NOT NULL,
    state TEXT NOT NULL CHECK (state IN ('DRAFT', 'LIVE', 'WITHDRAWN')),
    PRIMARY KEY (s, e),
    UNIQUE (s, e, b),
    FOREIGN KEY (s, help_spot) REFERENCES spot(s, p),
    FOREIGN KEY (s, b) REFERENCES station_safety_block(s, b)
) STRICT;

CREATE UNIQUE INDEX one_live_edition ON edition(s) WHERE state = 'LIVE';

CREATE TABLE edition_item (
    s TEXT,
    e INTEGER,
    b INTEGER NOT NULL,
    c TEXT,
    v INTEGER,
    seq INTEGER NOT NULL,
    sheet_side INTEGER CHECK (sheet_side IN (1, 2)),
    delta INTEGER NOT NULL CHECK (delta IN (0, 1)),
    PRIMARY KEY (s, e, c, v),
    UNIQUE (s, e, c),
    UNIQUE (s, e, seq),
    UNIQUE (s, c, v),
    FOREIGN KEY (s, e, b) REFERENCES edition(s, e, b),
    FOREIGN KEY (s, c, v, b) REFERENCES card_version(s, c, v, b)
) STRICT;

CREATE TABLE change_strip (
    s TEXT,
    e INTEGER,
    prior_e INTEGER,
    coverage TEXT NOT NULL CHECK (coverage IN ('MISSING', 'PARTIAL', 'VERIFIED')),
    PRIMARY KEY (s, e),
    FOREIGN KEY (s, e) REFERENCES edition(s, e),
    FOREIGN KEY (s, prior_e) REFERENCES edition(s, e),
    CHECK (coverage <> 'VERIFIED' OR (prior_e IS NOT NULL AND prior_e < e))
) STRICT;

-- C. Physical copy inventory

CREATE TABLE print_issue (
    i TEXT PRIMARY KEY,
    req TEXT NOT NULL UNIQUE,
    s TEXT NOT NULL,
    e INTEGER NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('CARD', 'WALK', 'SHEET', 'STRIP')),
    c TEXT,
    v INTEGER,
    p TEXT NOT NULL,
    state TEXT NOT NULL CHECK (state IN ('PENDING', 'OUT', 'RETURNED')),
    UNIQUE (s, e, i),
    FOREIGN KEY (s, e) REFERENCES edition(s, e),
    FOREIGN KEY (s, e, c, v) REFERENCES edition_item(s, e, c, v),
    FOREIGN KEY (s, p) REFERENCES spot(s, p),
    CHECK (
        (kind = 'CARD' AND c IS NOT NULL AND v IS NOT NULL)
        OR
        (kind <> 'CARD' AND c IS NULL AND v IS NULL)
    )
) STRICT;

-- D. Dependencies, aliases and conflicts

CREATE TABLE tag (
    t TEXT PRIMARY KEY,
    kind TEXT NOT NULL CHECK (
        kind IN ('STATION', 'PART', 'REV', 'SHEET', 'SLIDE', 'WIKI', 'HELP', 'SAFETY')
    ),
    code TEXT NOT NULL,
    UNIQUE (kind, code)
) STRICT;

CREATE TABLE alias (
    norm TEXT,
    t TEXT REFERENCES tag(t),
    PRIMARY KEY (norm, t)
) STRICT;

CREATE TABLE dependency_link (
    link INTEGER PRIMARY KEY,
    t TEXT NOT NULL REFERENCES tag(t),
    s TEXT,
    c TEXT,
    v INTEGER,
    e INTEGER,
    d TEXT REFERENCES source_document(d),
    FOREIGN KEY (s, c, v) REFERENCES card_version(s, c, v),
    FOREIGN KEY (s, e) REFERENCES edition(s, e),
    CHECK (
        (s IS NOT NULL AND c IS NOT NULL AND v IS NOT NULL AND e IS NULL AND d IS NULL)
        OR
        (s IS NOT NULL AND e IS NOT NULL AND c IS NULL AND v IS NULL AND d IS NULL)
        OR
        (d IS NOT NULL AND s IS NULL AND c IS NULL AND v IS NULL AND e IS NULL)
    )
) STRICT;

CREATE TABLE review_flag (
    s TEXT REFERENCES station(s),
    epoch INTEGER,
    d TEXT REFERENCES source_document(d),
    subject TEXT REFERENCES topic(subject),
    decision TEXT NOT NULL CHECK (decision IN ('OPEN', 'BENCH_CHECKED', 'UNRELATED')),
    PRIMARY KEY (s, epoch, d, subject)
) STRICT;

-- E. Change registration, withdrawal and permanent K4 failures

CREATE TABLE change_event (
    x TEXT PRIMARY KEY,
    s TEXT NOT NULL REFERENCES station(s),
    reason TEXT NOT NULL,
    week TEXT NOT NULL
) STRICT;

CREATE TABLE change_tag (
    x TEXT REFERENCES change_event(x),
    t TEXT REFERENCES tag(t),
    PRIMARY KEY (x, t)
) STRICT;

CREATE TABLE withdrawal (
    x TEXT REFERENCES change_event(x),
    s TEXT,
    e INTEGER,
    swept INTEGER NOT NULL DEFAULT 0 CHECK (swept IN (0, 1)),
    PRIMARY KEY (x, s, e),
    FOREIGN KEY (s, e) REFERENCES edition(s, e)
) STRICT;

CREATE TABLE takedown_item (
    x TEXT,
    s TEXT,
    e INTEGER,
    i TEXT,
    removed_by_reporting_shift_end INTEGER CHECK (removed_by_reporting_shift_end IN (0, 1)),
    ticked_before_next_shift INTEGER CHECK (ticked_before_next_shift IN (0, 1)),
    settled INTEGER NOT NULL DEFAULT 0 CHECK (settled IN (0, 1)),
    PRIMARY KEY (x, s, e, i),
    FOREIGN KEY (x, s, e) REFERENCES withdrawal(x, s, e),
    FOREIGN KEY (s, e, i) REFERENCES print_issue(s, e, i),
    CHECK (
        settled = 0 OR (
            removed_by_reporting_shift_end IS NOT NULL
            AND ticked_before_next_shift IS NOT NULL
        )
    )
) STRICT;

CREATE TABLE unrecovered_copy_exception (
    x TEXT NOT NULL,
    s TEXT NOT NULL,
    e INTEGER NOT NULL,
    i TEXT NOT NULL,
    reason TEXT NOT NULL CHECK (reason IN ('SPARE_MISSING', 'DRAWER_OR_APRON', 'TRANSFERRED_ROW')),
    logged_week TEXT NOT NULL,
    PRIMARY KEY (x, s, e, i),
    FOREIGN KEY (x, s, e, i) REFERENCES takedown_item(x, s, e, i)
) STRICT;

CREATE TABLE k4_failure (
    x TEXT REFERENCES change_event(x),
    reason TEXT,
    PRIMARY KEY (x, reason)
) STRICT;

-- F. Enforced issuance view and immutability / safety triggers

CREATE VIEW issuable AS
SELECT a.s, a.e
FROM edition a
JOIN station m USING (s)
JOIN change_strip u USING (s, e)
WHERE a.state = 'LIVE'
  AND m.held = 0
  AND a.epoch = m.epoch
  AND EXISTS (
      SELECT 1 FROM edition_item it
      WHERE it.s = a.s AND it.e = a.e
  )
  AND NOT EXISTS (
      SELECT 1
      FROM edition_item it
      JOIN card_version cv USING (s, c, v, b)
      JOIN source_document doc USING (d)
      WHERE it.s = a.s AND it.e = a.e
        AND (
            doc.kind <> 'BENCH'
            OR date(cv.expires_on) IS NULL
            OR date(cv.expires_on) <= date('now')
        )
  )
  AND NOT EXISTS (
      SELECT 1 FROM review_flag f
      WHERE f.s = a.s AND f.epoch = a.epoch AND f.decision = 'OPEN'
  )
  AND NOT EXISTS (
      SELECT 1 FROM withdrawal w
      WHERE w.s = a.s AND (
          w.swept = 0 OR EXISTS (
              SELECT 1 FROM takedown_item ti
              WHERE ti.x = w.x AND ti.s = w.s AND ti.e = w.e
                AND ti.settled = 0
                AND NOT EXISTS (
                    SELECT 1 FROM unrecovered_copy_exception uce
                    WHERE uce.x = ti.x AND uce.s = ti.s AND uce.e = ti.e AND uce.i = ti.i
                )
          )
      )
  )
  AND NOT EXISTS (SELECT 1 FROM k4_failure);

CREATE TRIGGER issue_guard
BEFORE INSERT ON print_issue
WHEN NEW.state <> 'PENDING' OR NOT EXISTS (
    SELECT 1 FROM issuable WHERE s = NEW.s AND e = NEW.e
)
BEGIN
    SELECT RAISE(ABORT, 'locked');
END;

CREATE TRIGGER out_guard
BEFORE UPDATE OF state ON print_issue
WHEN NOT (
    (
        OLD.state = 'PENDING' AND NEW.state = 'OUT'
        AND EXISTS (SELECT 1 FROM issuable WHERE s = NEW.s AND e = NEW.e)
    )
    OR
    (
        OLD.state IN ('PENDING', 'OUT') AND NEW.state = 'RETURNED'
    )
)
BEGIN
    SELECT RAISE(ABORT, 'locked');
END;

CREATE TRIGGER terminal_edition
BEFORE UPDATE OF state ON edition
WHEN OLD.state = 'WITHDRAWN'
  OR (OLD.state = 'LIVE' AND NEW.state <> 'WITHDRAWN')
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER freeze_live_edition_fields
BEFORE UPDATE OF b, season, epoch, help_role, help_spot, manifest ON edition
WHEN OLD.state <> 'DRAFT'
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER freeze_safety_block
BEFORE UPDATE ON station_safety_block
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER freeze_card_version
BEFORE UPDATE ON card_version
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER freeze_card_translation
BEFORE UPDATE ON card_translation
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER prevent_exception_delete
BEFORE DELETE ON unrecovered_copy_exception
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER freeze_live_edition_item_insert
BEFORE INSERT ON edition_item
WHEN EXISTS (SELECT 1 FROM edition WHERE s = NEW.s AND e = NEW.e AND state <> 'DRAFT')
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER freeze_live_edition_item_update
BEFORE UPDATE ON edition_item
WHEN EXISTS (SELECT 1 FROM edition WHERE s = OLD.s AND e = OLD.e AND state <> 'DRAFT')
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER freeze_live_edition_item_delete
BEFORE DELETE ON edition_item
WHEN EXISTS (SELECT 1 FROM edition WHERE s = OLD.s AND e = OLD.e AND state <> 'DRAFT')
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER breach_on_update
AFTER UPDATE ON takedown_item
WHEN NEW.removed_by_reporting_shift_end = 0
  OR NEW.ticked_before_next_shift = 0
BEGIN
    INSERT OR IGNORE INTO k4_failure VALUES (NEW.x, 'DEADLINE');
END;

CREATE TRIGGER breach_on_insert
AFTER INSERT ON takedown_item
WHEN NEW.removed_by_reporting_shift_end = 0
  OR NEW.ticked_before_next_shift = 0
BEGIN
    INSERT OR IGNORE INTO k4_failure VALUES (NEW.x, 'DEADLINE');
END;

CREATE TRIGGER freeze_deadline_facts
BEFORE UPDATE ON takedown_item
WHEN (
    OLD.removed_by_reporting_shift_end IS NOT NULL
    AND OLD.removed_by_reporting_shift_end IS NOT NEW.removed_by_reporting_shift_end
) OR (
    OLD.ticked_before_next_shift IS NOT NULL
    AND OLD.ticked_before_next_shift IS NOT NEW.ticked_before_next_shift
) OR OLD.settled > NEW.settled
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER prevent_k4_update
BEFORE UPDATE ON k4_failure
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;

CREATE TRIGGER prevent_k4_removal
BEFORE DELETE ON k4_failure
BEGIN
    SELECT RAISE(ABORT, 'immutable');
END;
