// Checks the example files in this folder against the rules in README.md.
// No dependencies. Run from the repository root:  node contracts/check.mjs
// It is a stand-in until the project has its own schema validation, and can be replaced by it.
//
// Every file outside broken/ must pass. Every file in broken/ must fail.

import { readFileSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));

// Column lists for the data sets whose fields the brief names (section 6). No column may be added or renamed.
const BRIEF_HEADERS = {
  "elfhr_seasonal_extract": "elf_key,department,hall_or_team,role,seasons_worked,previous_hall_or_team,contract_start,contract_end,left_early,onboarding_completed,preferred_language",
  "hollow_page_index": "page_id,title,space,author,owner,created,last_edited,views_last_season",
  "exit_survey": "response_id,department,seasons_worked,prepared_score,what_helped,what_was_missing",
  "incident_log": "incident_id,date,hall,equipment,seasons_worked,weeks_since_start,severity,description",
};
// Our own layouts. The brief gives no field list for these.
const OUR_HEADERS = {
  "hollow_page_texts": "page_id,text",
  "course_slides": "slide_id,day,title,slide_text,speaker_notes",
  "question_tally_summary": "hall,season,bench_shifts_observed,total_marks",
  "question_tally": "hall,season,wording,marks",
  "tally": "hall,season,wording,marks",
  "veteran_answers": "hall,question,answer_text",
  "translations_to_check": "question_id,language,line,source_line,translated_line",
};

// Keys that would record something about a person. None may appear anywhere in a draft or an edition.
const FORBIDDEN_KEYS = new Set([
  "author", "author_name", "veteran", "veteran_name", "elf", "elf_key", "elf_id", "name",
  "confirmed_by", "asked_by", "bench", "shift", "timestamp", "time",
]);

const STEPS = ["find", "check", "draft", "translate"];
const KINDS = ["routine", "hands-on"];
const PRINT_STATES = ["answer", "referral_hands_on", "referral_gap"];
const isDate = (v) => typeof v === "string" && /^\d{4}-\d{2}-\d{2}$/.test(v);
const isText = (v) => typeof v === "string" && v.trim().length > 0;
const isList = (v) => Array.isArray(v);

function forbiddenKeys(value, path = "") {
  if (Array.isArray(value)) return value.flatMap((v, i) => forbiddenKeys(v, `${path}[${i}]`));
  if (value && typeof value === "object") {
    return Object.entries(value).flatMap(([k, v]) => [
      ...(FORBIDDEN_KEYS.has(k) ? [`key "${k}" at ${path || "top level"} records something about a person`] : []),
      ...forbiddenKeys(v, path ? `${path}.${k}` : k),
    ]);
  }
  return [];
}

function header(doc, contract) {
  const e = [];
  if (doc.contract !== contract) e.push(`contract must be "${contract}"`);
  if (doc.version !== 1) e.push("version must be 1");
  if (doc.synthetic !== true) e.push("synthetic must be true in an example");
  return e;
}

function checkDraft(doc) {
  const e = [...header(doc, "draft"), ...forbiddenKeys(doc)];
  if (!STEPS.includes(doc.step)) e.push(`step must be one of ${STEPS.join(", ")}`);
  if (!["model", "person"].includes(doc.produced_by)) e.push('produced_by must be "model" or "person"');
  if (!["ok", "no_result"].includes(doc.result)) e.push('result must be "ok" or "no_result"');
  if (!isText(doc.hall)) e.push("hall is missing");
  if (doc.result === "no_result") {
    if (doc.payload !== null) e.push("a no_result draft carries no payload");
    return e;
  }
  const p = doc.payload;
  if (!p || typeof p !== "object") return [...e, "payload is missing"];
  if (doc.step === "find") {
    if (!isList(p.groups) || p.groups.length === 0) e.push("find: groups is empty");
    for (const g of p.groups ?? []) {
      if (!isText(g.text)) e.push("find: a group has no text");
      if (!isList(g.wordings) || g.wordings.length === 0) e.push("find: a group has no wordings");
      if (!Number.isInteger(g.marks) || g.marks < 0) e.push("find: marks must be a whole number");
    }
  } else if (!isText(p.question_id)) {
    e.push(`${doc.step}: question_id is missing`);
  }
  if (doc.step === "check") {
    const ids = new Set((p.sources ?? []).map((s) => s.id));
    for (const s of p.sources ?? []) {
      if (!["hollow_page", "slide"].includes(s.source)) e.push('check: source must be "hollow_page" or "slide"');
      if (!isText(s.id) || !isText(s.passage)) e.push("check: a source needs an id and a passage");
      for (const f of s.flags ?? []) if (!["stale", "no_owner", "duplicate"].includes(f)) e.push(`check: unknown flag "${f}"`);
    }
    for (const c of p.contradictions ?? []) {
      if (!isList(c.between) || c.between.length !== 2 || !c.between.every((id) => ids.has(id))) e.push("check: a contradiction must name two listed sources");
    }
  }
  if (doc.step === "draft") {
    if (!isList(p.parts) || p.parts.length === 0) e.push("draft: parts is empty");
    for (const part of p.parts ?? []) {
      if (!KINDS.includes(part.proposed_kind)) e.push(`draft: proposed_kind must be one of ${KINDS.join(", ")}`);
      if (part.proposed_kind === "hands-on" && (part.lines ?? []).length > 0) e.push("draft: a hands-on part carries no steps");
      if (part.proposed_kind === "routine" && (part.lines ?? []).length === 0) e.push("draft: a routine part needs steps");
    }
    if (!isList(p.open_questions)) e.push("draft: open_questions must be a list");
  }
  if (doc.step === "translate") {
    if (!isText(p.from) || !isText(p.to)) e.push("translate: from and to are missing");
    if (!isList(p.lines) || !isList(p.back_translation) || p.lines.length !== p.back_translation.length) e.push("translate: every line needs a back-translation");
    for (const s of p.shifts ?? []) if (!Number.isInteger(s.line) || s.line < 1 || s.line > (p.lines ?? []).length) e.push("translate: a shift must point at a line");
  }
  return e;
}

function checkEntry(entry, where, issued) {
  const e = [];
  if (!isText(entry.entry_id) || !isText(entry.question)) e.push(`${where}: entry_id and question are required`);
  if (!PRINT_STATES.includes(entry.print_state)) return [...e, `${where}: print_state must be one of ${PRINT_STATES.join(", ")}`];
  if (entry.print_state === "answer") {
    if (!isList(entry.lines) || entry.lines.length === 0) e.push(`${where}: an answer needs lines`);
    if (!isText(entry.confirmed_by_role)) e.push(`${where}: an answer needs confirmed_by_role`);
    if (!isDate(entry.confirmed_on) || !isDate(entry.review_by)) e.push(`${where}: an answer needs confirmed_on and review_by`);
    else if (entry.review_by < issued) e.push(`${where}: an answer past its review date cannot be printed`);
  } else if ((entry.lines ?? []).length > 0) {
    e.push(`${where}: only a confirmed answer may carry steps, and this entry is ${entry.print_state}`);
  }
  return e;
}

function checkEdition(doc) {
  const e = [...header(doc, "edition"), ...forbiddenKeys(doc)];
  if (!isText(doc.hall)) e.push("hall is missing");
  if (!Number.isInteger(doc.edition)) e.push("edition must be a whole number");
  if (!isDate(doc.issued)) e.push("issued must be a date");
  if (!doc.setup_lead || typeof doc.setup_lead !== "object") e.push("setup_lead must say where to find the setup lead on each shift");
  if (!isList(doc.sheets) || doc.sheets.length === 0) e.push("an edition needs at least one sheet");
  const answers = new Set();
  const linesByEntry = new Map();
  for (const sheet of doc.sheets ?? []) {
    if (!isText(sheet.language)) e.push("every sheet names its language");
    for (const entry of sheet.entries ?? []) {
      const where = `sheet ${sheet.language}, ${entry.entry_id}`;
      e.push(...checkEntry(entry, where, doc.issued));
      // Translated text, in a question or in the lines, is printed only with a reader's confirmation.
      const source = doc.sheets[0]?.language;
      const allowed = [source, sheet.language];
      if (!allowed.includes(entry.question_language)) e.push(`${where}: question_language must be the sheet's language or the source language`);
      let translated = entry.question_language !== source;
      if (entry.print_state === "answer") {
        answers.add(entry.entry_id);
        if (!allowed.includes(entry.line_language)) e.push(`${where}: line_language must be the sheet's language or the source language`);
        translated = translated || entry.line_language !== source;
        linesByEntry.set(`${sheet.language}/${entry.entry_id}`, JSON.stringify(entry.lines));
      }
      if (translated && !isDate(entry.translation_confirmed_on)) e.push(`${where}: translated text needs translation_confirmed_on, or must fall back to the source language`);
      if (!translated && "translation_confirmed_on" in entry) e.push(`${where}: text in the source language cannot carry a translation confirmation`);
    }
  }
  for (const card of doc.cards ?? []) {
    const where = `card ${card.card_id}`;
    e.push(...checkEntry({ ...card, question: card.card_id }, where, doc.issued));
    if (card.print_state !== "answer") e.push(`${where}: a card is printed only for a confirmed answer`);
    if (!answers.has(card.entry_id)) e.push(`${where}: its entry is not a printable answer in this edition`);
    const onSheet = linesByEntry.get(`${card.language}/${card.entry_id}`);
    if (onSheet !== undefined && onSheet !== JSON.stringify(card.lines)) e.push(`${where}: a card must say the same as its entry on the sheet`);
    if (!Number.isInteger(card.version) || !isText(card.language)) e.push(`${where}: version and language are required`);
    if (!isList(card.places) || card.places.length === 0 || !card.places.every((p) => isText(p.station) && isText(p.place))) e.push(`${where}: every card lists the stations and places where it hangs`);
  }
  for (const t of doc.take_down ?? []) {
    if (!isText(t.card_id) || !Number.isInteger(t.version) || !isText(t.station) || !isText(t.place)) e.push("take_down: card_id, version, station and place are required");
    if (!["superseded", "withdrawn"].includes(t.reason)) e.push('take_down: reason must be "superseded" or "withdrawn"');
  }
  if ((doc.take_down ?? []).some((t) => t.reason === "withdrawn") && !isText(doc.note_for_next_shift)) e.push("a withdrawal needs a note for the next shift");
  return e;
}

function checkAnswerKey(doc) {
  const e = header(doc, "answer-key");
  for (const g of doc.question_groups ?? []) if (!KINDS.includes(g.kind)) e.push(`answer key: kind must be one of ${KINDS.join(", ")}`);
  return e;
}

function checkCsv(file, text) {
  const first = text.split(/\r?\n/)[0].trim();
  const stem = file.replace(/\.csv$/, "").replace(/\.sample$/, "");
  const key = Object.keys({ ...BRIEF_HEADERS, ...OUR_HEADERS }).find((k) => stem === k) ?? (stem.startsWith("tally") ? "tally" : null);
  if (!key) return [`no column list is defined for ${file}`];
  const want = BRIEF_HEADERS[key] ?? OUR_HEADERS[key];
  return first === want ? [] : [`columns must be exactly: ${want}`];
}

function check(dir, file) {
  const text = readFileSync(join(here, dir, file), "utf8");
  if (file.endsWith(".csv")) return checkCsv(file, text);
  const doc = JSON.parse(text);
  if (doc.contract === "draft") return checkDraft(doc);
  if (doc.contract === "edition") return checkEdition(doc);
  if (doc.contract === "answer-key") return checkAnswerKey(doc);
  return [`unknown contract "${doc.contract}"`];
}

let failed = false;
for (const dir of ["data", "draft", "edition"]) {
  for (const file of readdirSync(join(here, dir)).sort()) {
    if (!/\.(json|csv)$/.test(file)) continue;
    const errors = check(dir, file);
    console.log(`${errors.length ? "FAIL" : "ok  "}  ${dir}/${file}`);
    for (const m of errors) console.log(`        ${m}`);
    if (errors.length) failed = true;
  }
}
for (const file of readdirSync(join(here, "broken")).sort()) {
  const errors = check("broken", file);
  console.log(`${errors.length ? "ok  " : "FAIL"}  broken/${file} ${errors.length ? "is rejected: " + errors[0] : "should have been rejected"}`);
  if (!errors.length) failed = true;
}
process.exit(failed ? 1 : 0);
