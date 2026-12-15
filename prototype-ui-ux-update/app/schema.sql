-- Draft by Codex, 15 December 2026. Not reviewed by the team.
PRAGMA foreign_keys = ON;
PRAGMA recursive_triggers = ON;

CREATE TABLE hall (
    h INTEGER PRIMARY KEY CHECK (h = 1),
    code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL
) STRICT;

CREATE TABLE role (
    r TEXT PRIMARY KEY CHECK (r IN ('setup_technician','shift_lead','quality_classifier','hall_admin')),
    h INTEGER NOT NULL REFERENCES hall(h)
) STRICT;

CREATE TABLE role_duty_state (
    r TEXT PRIMARY KEY REFERENCES role(r),
    active INTEGER NOT NULL CHECK (active IN (0,1)),
    deputy_active INTEGER NOT NULL CHECK (deputy_active IN (0,1))
) STRICT;

CREATE TABLE station (
    s TEXT PRIMARY KEY,
    h INTEGER NOT NULL REFERENCES hall(h),
    name TEXT NOT NULL,
    icon TEXT NOT NULL,
    area TEXT NOT NULL,
    safety_class TEXT NOT NULL DEFAULT 'UNCLASSIFIED'
        CHECK (safety_class IN ('UNCLASSIFIED','SAFETY','STANDARD')),
    epoch INTEGER NOT NULL DEFAULT 0,
    held INTEGER NOT NULL DEFAULT 1 CHECK (held IN (0,1))
) STRICT;

CREATE TABLE spot (
    s TEXT REFERENCES station(s),
    p TEXT,
    copy_class TEXT NOT NULL CHECK (copy_class IN ('HOOK','SPARE')),
    PRIMARY KEY (s,p),
    UNIQUE (s,p,copy_class)
) STRICT;

CREATE TABLE station_safety_block (
    s TEXT REFERENCES station(s),
    b INTEGER,
    approved_copy TEXT NOT NULL CHECK (length(trim(approved_copy)) > 0),
    policy_rev TEXT NOT NULL,
    PRIMARY KEY (s,b)
) STRICT;

CREATE TABLE hollow_page (
    page_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    space TEXT,
    owner TEXT,
    last_edited TEXT,
    has_text INTEGER NOT NULL CHECK (has_text IN (0,1)),
    text TEXT NOT NULL,
    labels_json TEXT NOT NULL,
    reasons_json TEXT NOT NULL,
    competing_ids_json TEXT NOT NULL
) STRICT;

CREATE TABLE source_document (
    d TEXT PRIMARY KEY,
    kind TEXT NOT NULL CHECK (kind IN ('BENCH','SLIDE','WIKI','NOTICE')),
    ref TEXT NOT NULL,
    rev TEXT NOT NULL,
    UNIQUE (kind,ref,rev)
) STRICT;

CREATE TABLE topic (
    subject TEXT PRIMARY KEY,
    mode TEXT NOT NULL CHECK (mode IN ('LOCATE','SHOW','ASK')),
    UNIQUE (subject,mode)
) STRICT;

CREATE TABLE source_fact (
    d TEXT REFERENCES source_document(d),
    s TEXT,
    subject TEXT REFERENCES topic(subject),
    p TEXT,
    PRIMARY KEY (d,s,subject,p),
    FOREIGN KEY (s,p) REFERENCES spot(s,p)
) STRICT;

CREATE TABLE card (
    s TEXT REFERENCES station(s),
    c TEXT,
    PRIMARY KEY (s,c)
) STRICT;

CREATE TABLE card_version (
    s TEXT,
    c TEXT,
    v INTEGER,
    b INTEGER NOT NULL,
    d TEXT NOT NULL REFERENCES source_document(d),
    mode TEXT NOT NULL CHECK (mode IN ('LOCATE','SHOW','ASK')),
    subject TEXT NOT NULL,
    place TEXT,
    hollow_page_id TEXT REFERENCES hollow_page(page_id),
    rev_code TEXT NOT NULL,
    body_json TEXT NOT NULL,
    pre_checks_json TEXT NOT NULL,
    change_note TEXT NOT NULL,
    verified_date TEXT,
    verified_week TEXT,
    expires_on TEXT,
    owner TEXT NOT NULL REFERENCES role(r),
    PRIMARY KEY (s,c,v),
    UNIQUE (s,c,v,b),
    FOREIGN KEY (s,c) REFERENCES card(s,c),
    FOREIGN KEY (s,b) REFERENCES station_safety_block(s,b),
    FOREIGN KEY (subject,mode) REFERENCES topic(subject,mode),
    FOREIGN KEY (d,s,subject,place) REFERENCES source_fact(d,s,subject,p),
    CHECK ((mode = 'LOCATE') = (place IS NOT NULL))
) STRICT;

CREATE TABLE edition (
    s TEXT REFERENCES station(s),
    e INTEGER,
    b INTEGER NOT NULL,
    rev_code TEXT NOT NULL,
    season INTEGER NOT NULL,
    epoch INTEGER NOT NULL,
    help_role TEXT NOT NULL REFERENCES role(r),
    help_spot TEXT NOT NULL,
    manifest TEXT NOT NULL,
    verified_date TEXT,
    state TEXT NOT NULL CHECK (state IN ('DRAFT','LIVE','WITHDRAWN')),
    PRIMARY KEY (s,e),
    UNIQUE (s,e,b),
    FOREIGN KEY (s,help_spot) REFERENCES spot(s,p),
    FOREIGN KEY (s,b) REFERENCES station_safety_block(s,b)
) STRICT;

CREATE UNIQUE INDEX one_live_edition ON edition(s) WHERE state = 'LIVE';

CREATE TABLE edition_item (
    s TEXT,
    e INTEGER,
    b INTEGER NOT NULL,
    c TEXT,
    v INTEGER,
    seq INTEGER NOT NULL,
    sheet_side INTEGER CHECK (sheet_side IN (1,2)),
    delta INTEGER NOT NULL CHECK (delta IN (0,1)),
    PRIMARY KEY (s,e,c,v),
    UNIQUE (s,e,c),
    UNIQUE (s,e,seq),
    UNIQUE (s,c,v),
    FOREIGN KEY (s,e,b) REFERENCES edition(s,e,b),
    FOREIGN KEY (s,c,v,b) REFERENCES card_version(s,c,v,b)
) STRICT;

CREATE TABLE change_strip (
    s TEXT,
    e INTEGER,
    prior_e INTEGER,
    summary TEXT NOT NULL,
    coverage TEXT NOT NULL CHECK (coverage IN ('MISSING','PARTIAL','VERIFIED')),
    PRIMARY KEY (s,e),
    FOREIGN KEY (s,e) REFERENCES edition(s,e),
    FOREIGN KEY (s,prior_e) REFERENCES edition(s,e),
    CHECK (coverage <> 'VERIFIED' OR (prior_e IS NOT NULL AND prior_e < e))
) STRICT;

CREATE TABLE print_issue (
    i TEXT PRIMARY KEY,
    req TEXT NOT NULL UNIQUE,
    s TEXT NOT NULL,
    e INTEGER NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('CARD','WALK','SHEET','STRIP')),
    copy_class TEXT NOT NULL CHECK (copy_class IN ('HOOK','SPARE')),
    c TEXT,
    v INTEGER,
    p TEXT NOT NULL,
    state TEXT NOT NULL CHECK (state IN ('PENDING','OUT','RETURNED')),
    UNIQUE (s,e,i),
    FOREIGN KEY (s,e) REFERENCES edition(s,e),
    FOREIGN KEY (s,e,c,v) REFERENCES edition_item(s,e,c,v),
    FOREIGN KEY (s,p,copy_class) REFERENCES spot(s,p,copy_class),
    CHECK ((kind = 'CARD' AND c IS NOT NULL AND v IS NOT NULL)
        OR (kind <> 'CARD' AND c IS NULL AND v IS NULL))
) STRICT;

CREATE UNIQUE INDEX one_card_per_spot ON print_issue(s,p)
    WHERE kind = 'CARD' AND state = 'OUT';

CREATE TABLE review_flag (
    s TEXT REFERENCES station(s),
    epoch INTEGER,
    d TEXT REFERENCES source_document(d),
    subject TEXT REFERENCES topic(subject),
    decision TEXT NOT NULL CHECK (decision IN ('OPEN','BENCH_CHECKED','UNRELATED')),
    PRIMARY KEY (s,epoch,d,subject)
) STRICT;

CREATE TABLE change_event (
    x TEXT PRIMARY KEY,
    s TEXT NOT NULL REFERENCES station(s),
    reason TEXT NOT NULL,
    week TEXT NOT NULL,
    UNIQUE (x,s)
) STRICT;

CREATE TABLE withdrawal (
    x TEXT,
    s TEXT,
    e INTEGER,
    stop_card_hung INTEGER NOT NULL DEFAULT 0 CHECK (stop_card_hung IN (0,1)),
    swept INTEGER NOT NULL DEFAULT 0 CHECK (swept IN (0,1)),
    PRIMARY KEY (x,s,e),
    FOREIGN KEY (x,s) REFERENCES change_event(x,s),
    FOREIGN KEY (s,e) REFERENCES edition(s,e)
) STRICT;

CREATE TABLE takedown_item (
    x TEXT,
    s TEXT,
    e INTEGER,
    i TEXT,
    removed_by_reporting_shift_end INTEGER CHECK (removed_by_reporting_shift_end IN (0,1)),
    ticked_before_next_shift INTEGER CHECK (ticked_before_next_shift IN (0,1)),
    settled INTEGER NOT NULL DEFAULT 0 CHECK (settled IN (0,1)),
    PRIMARY KEY (x,s,e,i),
    FOREIGN KEY (x,s,e) REFERENCES withdrawal(x,s,e),
    FOREIGN KEY (s,e,i) REFERENCES print_issue(s,e,i)
) STRICT;

CREATE TABLE unrecovered_copy_exception (
    x TEXT,
    s TEXT,
    e INTEGER,
    i TEXT,
    reason TEXT NOT NULL CHECK (reason IN ('SPARE_MISSING','DRAWER_OR_APRON','TRANSFERRED_ROW')),
    logged_week TEXT NOT NULL,
    PRIMARY KEY (x,s,e,i),
    FOREIGN KEY (x,s,e,i) REFERENCES takedown_item(x,s,e,i)
) STRICT;

CREATE TABLE k4_failure (
    x TEXT REFERENCES change_event(x),
    s TEXT NOT NULL REFERENCES station(s),
    reason TEXT NOT NULL,
    PRIMARY KEY (x,reason),
    FOREIGN KEY (x,s) REFERENCES change_event(x,s)
) STRICT;

-- Require positive evidence of cover. A missing duty row also blocks issuance.
CREATE VIEW issuable(s,e) AS
SELECT a.s,a.e FROM edition a JOIN station m USING (s)
WHERE a.state = 'LIVE' AND m.held = 0 AND m.safety_class <> 'UNCLASSIFIED'
  AND a.epoch = m.epoch
  AND EXISTS (SELECT 1 FROM edition_item WHERE s=a.s AND e=a.e)
  AND EXISTS (SELECT 1 FROM role_duty_state WHERE r=a.help_role AND (active OR deputy_active))
  AND NOT EXISTS (
      SELECT 1 FROM edition_item it JOIN card_version cv USING (s,c,v,b)
      JOIN source_document doc USING (d)
      WHERE it.s=a.s AND it.e=a.e AND (
          doc.kind <> 'BENCH' OR date(cv.expires_on) IS NULL
          OR date(cv.expires_on) <= date('now')
          OR NOT EXISTS (SELECT 1 FROM role_duty_state
                         WHERE r=cv.owner AND (active OR deputy_active))))
  AND NOT EXISTS (SELECT 1 FROM review_flag
                  WHERE s=a.s AND epoch=a.epoch AND decision='OPEN')
  AND NOT EXISTS (
      SELECT 1 FROM withdrawal w JOIN takedown_item t USING (x,s,e)
      JOIN print_issue pi USING (s,e,i)
      WHERE w.s=a.s AND w.stop_card_hung=0 AND t.settled=0 AND pi.copy_class='HOOK')
  AND NOT EXISTS (SELECT 1 FROM k4_failure);

CREATE TRIGGER issue_guard BEFORE INSERT ON print_issue
WHEN NEW.state <> 'PENDING' OR NOT EXISTS (SELECT 1 FROM issuable WHERE s=NEW.s AND e=NEW.e)
BEGIN SELECT RAISE(ABORT,'Printing blocked. Check station and hall status.'); END;

CREATE TRIGGER out_guard BEFORE UPDATE OF state ON print_issue
WHEN NOT ((OLD.state='PENDING' AND NEW.state='OUT'
           AND EXISTS (SELECT 1 FROM issuable WHERE s=NEW.s AND e=NEW.e))
       OR (OLD.state IN ('PENDING','OUT') AND NEW.state='RETURNED'))
BEGIN SELECT RAISE(ABORT,'This copy cannot be issued.'); END;

CREATE TRIGGER freeze_print_copy_class
BEFORE UPDATE OF i,req,s,e,kind,copy_class,c,v,p ON print_issue
BEGIN SELECT RAISE(ABORT,'Print identity and copy class are permanent.'); END;

CREATE TRIGGER draft_first BEFORE INSERT ON edition WHEN NEW.state <> 'DRAFT'
BEGIN SELECT RAISE(ABORT,'Start with a draft edition.'); END;

CREATE TRIGGER verify_live_edition_guard BEFORE UPDATE OF state ON edition
WHEN OLD.state = 'DRAFT' AND NEW.state = 'LIVE'
BEGIN
    SELECT RAISE(ABORT,'Quality must classify this station before verification.')
      WHERE NOT EXISTS (SELECT 1 FROM station WHERE s=NEW.s
                        AND safety_class <> 'UNCLASSIFIED' AND epoch=NEW.epoch);
    SELECT RAISE(ABORT,'Complete a current bench check before verification.')
      WHERE date(NEW.verified_date) IS NULL
         OR NOT EXISTS (SELECT 1 FROM edition_item WHERE s=NEW.s AND e=NEW.e)
         OR EXISTS (
            SELECT 1 FROM edition_item it JOIN card_version cv USING (s,c,v,b)
            JOIN source_document doc USING (d)
            WHERE it.s=NEW.s AND it.e=NEW.e AND (
                doc.kind <> 'BENCH' OR date(cv.verified_date) IS NULL
                OR date(cv.expires_on) IS NULL OR date(cv.expires_on) <= date('now')
                OR cv.owner <> 'setup_technician'));
    SELECT RAISE(ABORT,'Resolve open review flags before verification.')
      WHERE EXISTS (SELECT 1 FROM review_flag
                    WHERE s=NEW.s AND epoch=NEW.epoch AND decision='OPEN');
    SELECT RAISE(ABORT,'Restore duty cover for the call role and technician.')
      WHERE NOT EXISTS (SELECT 1 FROM role_duty_state
                        WHERE r=NEW.help_role AND (active OR deputy_active))
         OR EXISTS (SELECT 1 FROM edition_item it JOIN card_version cv USING (s,c,v,b)
                    WHERE it.s=NEW.s AND it.e=NEW.e AND NOT EXISTS (
                        SELECT 1 FROM role_duty_state WHERE r=cv.owner AND (active OR deputy_active)));
END;

CREATE TRIGGER terminal_edition BEFORE UPDATE OF state ON edition
WHEN OLD.state='WITHDRAWN' OR (OLD.state='LIVE' AND NEW.state <> 'WITHDRAWN')
BEGIN SELECT RAISE(ABORT,'Withdrawn editions cannot be reactivated.'); END;

CREATE TRIGGER freeze_live_edition_fields
BEFORE UPDATE OF s,e,b,rev_code,season,epoch,help_role,help_spot,manifest,verified_date ON edition
WHEN OLD.state <> 'DRAFT'
BEGIN SELECT RAISE(ABORT,'Verified editions are immutable.'); END;

CREATE TRIGGER freeze_safety_block BEFORE UPDATE ON station_safety_block
BEGIN SELECT RAISE(ABORT,'Safety copy is immutable.'); END;

CREATE TRIGGER freeze_safety_block_delete BEFORE DELETE ON station_safety_block
BEGIN SELECT RAISE(ABORT,'immutable'); END;

CREATE TRIGGER freeze_card_version BEFORE UPDATE ON card_version
BEGIN SELECT RAISE(ABORT,'Card versions are immutable.'); END;

CREATE TRIGGER freeze_card_version_delete BEFORE DELETE ON card_version
BEGIN SELECT RAISE(ABORT,'immutable'); END;

CREATE TRIGGER freeze_live_edition_item_insert BEFORE INSERT ON edition_item
WHEN EXISTS (SELECT 1 FROM edition WHERE s=NEW.s AND e=NEW.e AND state <> 'DRAFT')
BEGIN SELECT RAISE(ABORT,'Verified edition items are immutable.'); END;

CREATE TRIGGER freeze_live_edition_item_update BEFORE UPDATE ON edition_item
WHEN EXISTS (SELECT 1 FROM edition WHERE state <> 'DRAFT'
             AND ((s=OLD.s AND e=OLD.e) OR (s=NEW.s AND e=NEW.e)))
BEGIN SELECT RAISE(ABORT,'Verified edition items are immutable.'); END;

CREATE TRIGGER freeze_live_edition_item_delete BEFORE DELETE ON edition_item
WHEN EXISTS (SELECT 1 FROM edition WHERE s=OLD.s AND e=OLD.e AND state <> 'DRAFT')
BEGIN SELECT RAISE(ABORT,'Verified edition items are immutable.'); END;

CREATE TRIGGER spare_only BEFORE INSERT ON unrecovered_copy_exception
WHEN NOT EXISTS (SELECT 1 FROM print_issue WHERE i=NEW.i AND copy_class='SPARE')
BEGIN SELECT RAISE(ABORT,'Only spare copies may be logged as missing.'); END;

CREATE TRIGGER prevent_exception_delete BEFORE DELETE ON unrecovered_copy_exception
BEGIN SELECT RAISE(ABORT,'Missing copy records are permanent.'); END;

CREATE TRIGGER prevent_exception_update BEFORE UPDATE ON unrecovered_copy_exception
BEGIN SELECT RAISE(ABORT,'Missing copy records are permanent.'); END;

CREATE TRIGGER k4_safety_only_guard BEFORE INSERT ON k4_failure
WHEN NOT EXISTS (SELECT 1 FROM station WHERE s=NEW.s AND safety_class='SAFETY')
BEGIN SELECT RAISE(ABORT,'Only a safety station may halt the hall.'); END;

CREATE TRIGGER prevent_k4_update BEFORE UPDATE ON k4_failure
BEGIN SELECT RAISE(ABORT,'Safety breaches are permanent.'); END;

CREATE TRIGGER prevent_k4_removal BEFORE DELETE ON k4_failure
BEGIN SELECT RAISE(ABORT,'Safety breaches are permanent.'); END;
