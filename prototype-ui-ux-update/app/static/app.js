// Draft by Codex, 15 December 2026. Not reviewed by the team.
const $ = selector => document.querySelector(selector);
const desk = $('#desk');
const modal = $('dialog');
const tech = 'setup_technician', lead = 'shift_lead', quality = 'quality_classifier', admin = 'hall_admin';
const roles = { [tech]: 'Setup Technician', [lead]: 'Shift Lead', [quality]: 'Quality', [admin]: 'Hall Admin' };
const esc = value => String(value ?? '').replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const roleName = key => Object.hasOwn(roles, key) ? roles[key] : 'Unassigned';
const stationPath = id => '/api/stations/' + encodeURIComponent(id);
const pages = ['Floor', 'Handover', 'Hollow', 'Report'];
let state, detail, role = tech, page = 'Floor', filter = 'All';
let query = '', label = '', loading = false, generation = 0, searchTimer, toastTimer;
const canPull = () => role === tech || role === lead;
const canSwap = s => role === tech || (role === lead && s.safety_class === 'STANDARD');
const uncovered = () => [tech, lead].filter(key =>
  !state.duty_roles?.some(r => r.role === key && (r.active || r.deputy_active)));
const locked = () => state.k4_halted || uncovered().length > 0;
const station = id => state.stations.find(s => s.station_id === id);
const stopped = s => ['STOP_CARD', 'STOP_PENDING'].includes(s.floor_status);
const hung = s => s.open_withdrawal?.stop_card_hung ?? s.stop_card_hung ?? s.hooks?.some(h => h.status === 'STOP_CARD');
const urgency = s => stopped(s) ? (hung(s) ? 1 : 0) : s.floor_status === 'READY' ? 3 : 2;
const pendingHooks = s => s.hooks.filter(h => h.copy_class === 'HOOK' &&
  (h.status === 'STALE' || (h.status === 'EMPTY' && s.active_rev_code)));

function notice(message) {
  const toast = modal.open ? $('#dialog-message') : $('#toast');
  clearTimeout(toastTimer);
  toast.textContent = message;
  if (!modal.open) toastTimer = setTimeout(() => { toast.textContent = ''; }, 4800);
}

async function request(path, body, pdf = false) {
  const options = { headers: { 'X-Bench-Role': role }, redirect: 'error', cache: 'no-store' };
  if (body) {
    options.method = 'POST';
    options.headers['Content-Type'] = 'application/json';
    options.body = JSON.stringify(body);
  }
  const response = await fetch(path, options);
  if (!response.ok) {
    const { error } = await response.json().catch(() => ({}));
    const safe = typeof error === 'string' && !/_|\b(?:epoch|strict|issuable|k4)\b|AF-\w/i.test(error);
    throw new Error(safe ? error : pdf ? 'Printing Locked. Check the station and duty cover.' :
      'Could not finish. Check your role and the station.');
  }
  if (!pdf) return response.json();
  if (!response.headers.get('Content-Type')?.startsWith('application/pdf')) throw new Error('No printable sheet was returned.');
  return response.blob();
}

async function printSheet(file) {
  // A plain link cannot carry the role. Reserve the tab during the click.
  const tab = window.open('about:blank', '_blank');
  if (!tab) return notice('Allow new tabs for this hall to open the sheet.');
  tab.opener = null;
  try {
    const url = URL.createObjectURL(await request('/api/pdf/' + file, null, true));
    tab.location.replace(url);
    setTimeout(() => URL.revokeObjectURL(url), 120000);
  } catch (error) {
    tab.close();
    notice(error.message);
  }
}

function button(action, text, value = '', kind = '', glyph = '', id = '') {
  return `<button type="button" class="${kind}" data-do="${action}" data-value="${esc(value)}" data-id="${esc(id)}">
    ${glyph ? icon(glyph) : ''}${esc(text)}</button>`;
}
const print = (file, text, kind = '') => button('print', text, file, kind, 'printer');
const goRole = key => button('role', 'Switch to ' + (key === tech ? 'Setup Tech' : roleName(key)), key, 'primary');
const code = value => `<span class="code">${esc(value)}</span>`;
const tag = (text, tone, glyph) => `<span class="tag ${tone}">${glyph ? icon(glyph, 17) : ''}${esc(text)}</span>`;
const title = s => `${code(s.station_id)} ${esc(s.name)}`;

function chromeBar() {
  document.title = `Bench Guide · ${state.hall.name}`;
  $('#hall-note').textContent = `Bench Guide v3.2 · Synthetic ${state.hall.name} pilot (invented safety classes) · Loopback 127.0.0.1`;
  const stops = state.stations.filter(stopped).length;
  const n = stops + state.stations.reduce((total,s) => total +
    (s.floor_status === 'SWAP_NEEDED' ? pendingHooks(s).length : 0), 0);
  const current = state.roles.find(r => r.id === role);
  $('#mast').innerHTML = `<div class="brand row">${icon('pine', 42)}
    <div><b>Bench Guide</b><small>${esc(state.hall.name)} · Paper Cards Only</small></div></div>
    <nav aria-label="Hall desks">${pages.map(p => {
      const count = p === 'Floor' ? state.stations.length : p === 'Handover' ? n : 0;
      return `<button data-do="page" data-value="${p}" ${p === page ? 'aria-current="page"' : ''}>
        ${p}${count > 0 ? `<span class="count ${p === 'Handover' ? (stops ? 'hot' : 'due') : ''}">${esc(count)}</span>` : ''}</button>`;
    }).join('')}</nav>
    <label class="role" title="${esc(current?.can_do)}">Role:
      <select id="role" aria-description="${esc(current?.can_do)}">${state.roles.map(r =>
        `<option value="${esc(r.id)}" ${r.id === role ? 'selected' : ''}>${esc(r.short)}</option>`).join('')}</select></label>`;
  $('#reset').disabled = false;
  $('#reset').innerHTML = icon('reset', 17) + 'Reset Demo';
}
function warning() {
  if (!locked()) return '';
  return `<div role="alert" class="banner row">${icon('stop', 28)}
    ${state.k4_halted ? 'STOP — Safety station on hold. Bench card printing locked across the hall.' :
    `Printing Locked — No duty cover for ${uncovered().map(roleName).join(' and ')}. Check Role Duty Cover in Report.`}</div>`;
}
function chip(action, name, selected, count) {
  return `<button class="chip" data-do="${action}" data-value="${esc(name)}" aria-pressed="${selected}">
    ${esc(name)}${count == null ? '' : ` <b>${esc(count)}</b>`}</button>`;
}

const statuses = {
  READY: ['good', 'Current', 'check'], STOP_CARD: ['danger', 'STOP CARD', 'stop'],
  STOP_PENDING: ['danger', 'STOP CARD', 'stop'],
  SWAP_NEEDED: ['warn', 'Swap Paper', 'swap'], NEEDS_VERIFY: ['warn', 'Needs Check', 'alert'],
  UNCLASSIFIED: ['warn', 'Needs Safety Class', 'shield']
};
const spots = {
  CURRENT: ['good', 'Current', 'check'], STOP_CARD: ['danger', 'Stop Card', 'stop'],
  STALE: ['warn', 'Swap', 'swap'], UNRECOVERED: ['absent', 'Missing', 'alert'], EMPTY: ['absent', 'Empty', '']
};
function tile(s) {
  const [tone, name, glyph] = statuses[s.floor_status];
  const stale = s.hooks.filter(h => h.status === 'STALE' && h.copy_class === 'HOOK').length;
  const hints = {
    READY: 'All hooks current',
    UNCLASSIFIED: 'Quality must classify', NEEDS_VERIFY: 'Run a bench check',
    SWAP_NEEDED: !s.active_rev_code ? 'Verify a replacement card' :
      stale ? (stale === 1 ? '1 hook needs swap' : `${stale} hooks need swaps`) : 'Hang the verified card'
  };
  return `<button class="tile ${tone}" data-do="station" data-value="${esc(s.station_id)}">
    <span class="tile-head"><span class="tool">${icon(s.icon, 44)}</span>
      <span>${code(s.station_id)}<strong>${esc(s.name)}</strong></span>
      ${s.attention_count || tone === 'danger' ? `<span class="bell">${icon('bell', 22)}${s.attention_count ? esc(s.attention_count) : ''}</span>` : ''}</span>
    <span class="row">${tag(name + (tone === 'good' ? ' · ' + s.active_rev_code : ''), tone, glyph)}
      ${s.safety_class === 'SAFETY' ? tag('SAFETY', 'shield', 'shield') : ''}</span>
    <span class="row hooks">${s.hooks.map(h => {
      const [color, status, symbol] = spots[h.status];
      return `<span class="${color}" title="${esc(h.rev_code)} · ${status}">${symbol ? icon(symbol, 15) : ''}
        ${esc(h.copy_class === 'SPARE' ? 'Spare' : h.spot)}<span class="sr"> ${status}</span></span>`;
    }).join('')}</span>
    <span class="between hint">${stopped(s) ? (hung(s) ? 'Stop Card is up' : 'Hang Stop Card now') : hints[s.floor_status]}${icon('next', 17)}</span></button>`;
}
function floor() {
  const all = [...state.stations].sort((a,b) => urgency(a) - urgency(b) || a.station_id.localeCompare(b.station_id));
  const groups = { All: all, 'Stop Card': [], 'Checks & Swaps': [], Current: [] };
  for (const s of all) {
    groups[s.floor_status === 'READY' ? 'Current' : stopped(s) ? 'Stop Card' : 'Checks & Swaps'].push(s);
  }
  return `<h1 class="sr">Station floor</h1><div class="between toolbar">
    <div class="row filters">${Object.entries(groups).map(([k,v]) => chip('filter', k, filter === k, v.length)).join('')}</div>
    <div class="row">${print('walk','Print First-Hour Walk') + print('strip','Print Change Strip')}</div></div>
    <div class="grid">${groups[filter].map(tile).join('') || '<h2>All clear!</h2>'}</div>`;
}

function safetyRule(s) {
  return `<div class="rule"><h3>${icon('shield')} Safety Rule</h3>${esc(s.safety_copy)}</div>`;
}
function steps(s) {
  return `<h3>Before Switch-On</h3>
    <ul class="checks">${s.pre_checks.map(t => `<li>${icon('check',22)}${esc(t)}</li>`).join('')}</ul>
    <h3>Steps</h3><ol class="steps">${s.steps.map(t => `<li>${esc(t)}</li>`).join('')}</ol>`;
}
function paper(s) {
  if (stopped(s)) return `<article class="paper stopped">
    ${hung(s) ? '' : '<div class="urgent">ACTION NOW: PULL OLD CARD &amp; HANG THIS STOP CARD</div>'}
    ${icon('stop', 72)}<h2>STOP CARD</h2>
    <strong>${title(s)}</strong>
    <p>This station is not checked right now. Do not start it. Call the shift lead.</p>
    ${role === tech && s.steps.length ? `<details><summary>Peek at withdrawn steps</summary>
      <strong>Withdrawn · Do not use</strong>${safetyRule(s)}${steps(s)}</details>` : ''}</article>`;
  const verified = s.floor_status === 'READY' || (s.floor_status === 'SWAP_NEEDED' && s.active_rev_code);
  let instructions = steps(s);
  if (!verified) {
    instructions = s.floor_status === 'UNCLASSIFIED'
      ? `<details class="draft-steps"><summary>Preview unverified draft steps (do not use yet)</summary>${instructions}</details>`
      : `<div class="draft-steps"><strong>Draft steps (not bench-checked yet)</strong>${instructions}</div>`;
  }
  return `<article class="paper${verified ? '' : ' draft'}">
    <div class="paper-top between">${code(s.station_id + ' · ' + (verified ? s.active_rev_code : 'Draft'))}
      ${tag(s.safety_class === 'UNCLASSIFIED' ? 'Needs Safety Class' : s.safety_class,'shield','shield')}</div>
    ${verified ? `<div class="verified">Verified ${esc(s.verified_date)} · ${roleName(s.verifier_role)}</div>`
      : '<div class="draft-warning">DRAFT — DO NOT USE ON BENCH YET</div>'}
    <div class="paper-body">${safetyRule(s)}${instructions}</div>
    <div class="call"><b>Call: ${roleName(s.call_role)}</b> · If anything looks wrong, STOP and call the shift lead.</div>
  </article>`;
}
const normalPrint = (s, text) => s.issuable && !locked() ?
  print('card/' + encodeURIComponent(s.station_id), text, 'primary') : tag('Printing Locked','danger','lock');
const replacement = (s, text) => role === tech ? button('edit',text,'','primary','plus') : goRole(tech);
function stopActions(s) {
  const up = hung(s);
  const pdf = print('stop/' + encodeURIComponent(s.station_id), (up ? '' : '1. ') + 'Print Stop Card PDF', up ? '' : 'red');
  if (up) return pdf;
  return pdf + (canPull() ? button('hang','2. Confirm Stop Card is Hanging','','','check',s.station_id) : goRole(lead));
}
function swap(s, h) {
  if (!canSwap(s)) return goRole(s.safety_class === 'SAFETY' ? tech : lead);
  // The last stale hook has to be cleared before the server unlocks printing.
  if (!s.active_rev_code) return tag('Needs Bench Check','warn','alert');
  if (locked()) return tag('Printing Locked', 'danger', 'lock');
  const empty = h.status === 'EMPTY';
  return button(empty ? 'fill' : 'swap',empty ? 'Confirm New Card Hung' : 'Confirm Old Card Swapped',
    empty ? h.spot : h.issue_id,'primary','swap',s.station_id);
}
function actions(s) {
  const [tone] = statuses[s.floor_status];
  let heading, body;
  switch (s.floor_status) {
    case 'UNCLASSIFIED':
      heading = 'Pick safety class to unlock this bench';
      body = role === quality ? button('classify','Mark as Safety Station','SAFETY','primary','shield') +
        button('classify','Mark as Standard Station','STANDARD') :
        '<p>Switch role to Quality to classify</p>' + goRole(quality);
      break;
    case 'STOP_PENDING':
    case 'STOP_CARD':
      heading = hung(s) ? 'Stop Card is up' : 'STOP — Do Not Start';
      body = (s.open_withdrawal?.reason ? `<p>${esc(s.open_withdrawal.reason)}</p>` : '') +
        (hung(s) ? '<p>Bench Card printing locked until a Setup Tech verifies a new revision.</p>' : '') +
        stopActions(s) + (hung(s) ? replacement(s,'Write & Verify New Rev') : '');
      break;
    case 'NEEDS_VERIFY':
      heading = 'Needs Bench Check';
      body = replacement(s,'Write & Bench-Check Card');
      break;
    case 'SWAP_NEEDED':
      heading = 'Swap Paper';
      body = (!s.active_rev_code ? '<p>Verify a replacement before swapping paper.</p>' :
        !s.issuable && pendingHooks(s).some(h => h.status === 'STALE') ?
          '<p>Printing Locked — Remove the old cards from the hooks before printing replacements.</p>' :
          normalPrint(s,'Print New Card PDF')) +
        pendingHooks(s).map(h =>
          `<div class="between"><b>${esc(h.spot)}</b>${swap(s,h)}</div>`).join('') +
        (!s.active_rev_code ? replacement(s, 'Write New Rev') :
          role === tech ? button('edit','Write New Rev') : '');
      break;
    default:
      heading = 'All hooks current';
      body = normalPrint(s,'Print Bench Card (PDF)') + `<div class="row">
        ${role === tech ? button('edit','Write New Rev') : ''}
        ${canPull() ? button('pull','Pull Card','','','stop') : goRole(lead)}</div>`;
  }
  return `<section class="panel stack action ${tone}"><h2>${heading}</h2>${body}</section>`;
}
function hookPanel(s) {
  return `<section class="panel"><h2>Floor Hooks &amp; Spares</h2>${s.hooks.map(h => {
    const [color, name, glyph] = spots[h.status];
    const missing = h.copy_class === 'SPARE' && h.status === 'STALE' && canPull();
    return `<div class="item"><div class="between"><strong>${esc(h.spot)} ${h.rev_code ? '· ' + code(h.rev_code) : ''}</strong>
      ${tag(name,color,glyph)}</div>
      ${missing ? `<div class="row">${button('missing','Mark Missing Spare',h.issue_id)}</div>` : ''}</div>`;
  }).join('')}</section>`;
}
function workspace(s) {
  const i = state.stations.findIndex(t => t.station_id === s.station_id);
  const adjacent = offset => state.stations[(i + offset + state.stations.length) % state.stations.length].station_id;
  return `<div class="between toolbar"><div class="row">${button('page','Floor','Floor','quiet','arrowLeft')}
    <span class="slash">/</span><h1>${title(s)}</h1></div>
    <div class="row">${button('station','Previous',adjacent(-1),'','arrowLeft') + button('station','Next',adjacent(1),'','next')}</div></div>
    <div class="workspace">${paper(s)}<aside class="stack desk-side">${actions(s)}${hookPanel(s)}
      <section class="panel stack"><h2>${icon('wiki')} Linked Hollow Page</h2>
        ${s.hollow_page ? source(s.hollow_page, true) : '<p>No page linked</p>'}
        ${role === tech ? button('picker','Link / Change Hollow Page','','','search') : goRole(tech)}</section>
      <details class="panel"><summary>${icon('history')} Revision History (${s.history.length})</summary>
        ${s.history.map(h => `<div class="item">${code(h.rev_code)} · ${h.state === 'LIVE' ? 'Current' : 'Withdrawn'}
          · ${esc(h.verified_date)} · ${roleName(h.verifier_role)}</div>`).join('')}</details>
    </aside></div>`;
}

function showModal(heading, content, footer = '') {
  modal.innerHTML = `<div class="between modal-bar"><h2 id="dialog-title">${esc(heading)}</h2>
    ${button('close','Close','','quiet','close')}</div><div class="modal-body stack">${content}</div>
    <p id="dialog-message" role="alert"></p>${footer}`;
  modal.showModal();
}
const tick = (name, text, checked = false) =>
  `<label class="tick"><input name="${name}" type="checkbox" ${checked ? 'checked' : 'required'}>${text}</label>`;
function stepInput(value, index) {
  return `<li><input name="step" aria-label="Step ${index + 1}" required value="${esc(value)}">
    <button type="button" class="quiet" data-do="remove" aria-label="Remove step ${index + 1}">${icon('close')}</button></li>`;
}
function edit(s) {
  showModal(s.station_id + ' · Write & Bench-Check Card', `<form id="edit" class="stack">
    <div class="rule"><h3>${icon('lock')} Protected Safety Rule</h3>${esc(s.safety_copy)}</div>
    <label>Before Switch-On · One check per line<textarea name="checks" rows="3" required>${esc(s.pre_checks.join('\n'))}</textarea></label>
    <div><h3>Steps</h3><ol class="steps" id="step-list">${(s.steps.length ? s.steps : ['']).map(stepInput).join('')}</ol>
      ${button('add','Add Step','','','plus')}</div>
    <label>What changed?<input name="change" required placeholder="Short note for the Change Strip"></label>
    <fieldset class="stack"><legend>Bench Check</legend>
      ${tick('run','I ran this station on the floor with these exact steps.')}
      ${tick('safe','Safety wording above is still true for this bench.')}
      ${tick('hang','Hang new revision on free hooks right away',true)}</fieldset></form>`,
    `<div class="between modal-footer"><small id="publish-help" role="status"></small>
      <button id="publish" type="submit" form="edit" class="primary" aria-describedby="publish-help" disabled>Verify &amp; Publish Rev</button></div>`);
  checkEdit();
}
function pullDialog() {
  showModal('Pull Card · ' + detail.station_id, `<form id="pull" class="stack">
    <label>Why are you pulling this card?<input name="reason" required autofocus></label>
    <label class="tick"><input name="october" type="checkbox">October hold — no verifier free</label>
    <button class="red">${icon('stop')} Pull Card</button></form>`);
}
function checkEdit(invalidate = false) {
  const form = $('#edit');
  if (invalidate) form.elements.run.checked = form.elements.safe.checked = false;
  const f = form.elements;
  const hint = form.getAttribute('aria-busy') === 'true' ? 'Publishing…' :
    !f.checks.value.trim() ? 'Add a Before Switch-On check.' :
    [...form.querySelectorAll('[name=step]')].some(el => !el.value.trim()) ? 'Fill in or remove empty steps.' :
    !f.change.value.trim() ? 'Describe what changed.' :
    !f.run.checked || !f.safe.checked ? 'Tick both Bench Check boxes above to publish.' : '';
  $('#publish-help').textContent = hint;
  $('#publish').disabled = !!hint;
}

function handover(data) {
  const stops = data.stop_cards.map(row => {
    const s = { ...station(row.station_id), ...row };
    return `<article class="panel danger between"><div><h3>${title(s)}</h3>
      ${hung(s) ? 'Stop Card is up' : 'Hang Stop Card now'}</div>
      <div class="row">${stopActions(s)}${button('station','Open Station',s.station_id)}</div></article>`;
  }).join('');
  // Older handover responses list stale copies only. Empty hooks have no old issue ID.
  const hooks = [...data.swap_hooks];
  for (const s of state.stations.filter(s => s.floor_status === 'SWAP_NEEDED')) {
    for (const h of pendingHooks(s)) {
      if (h.status === 'EMPTY' && !hooks.some(row => row.station_id === s.station_id && row.spot === h.spot)) {
        hooks.push({ ...h, station_id: s.station_id });
      }
    }
  }
  const swaps = hooks.map(h => {
    const s = station(h.station_id);
    return `<article class="panel warn between"><div><h3>${title(s)}</h3>
      ${esc(h.spot)} · ${code(h.old_rev_code ?? h.rev_code ?? 'Empty')} → ${code(h.new_rev_code ?? s.active_rev_code ?? 'Needs Check')}</div>
      <div class="row">${swap(s,h)}${button('station','Open Station',s.station_id)}</div></article>`;
  }).join('');
  const missing = data.missing_spares.map(h => `<div class="item">
    ${title(station(h.station_id))} · ${esc(h.spot)} · ${code(h.rev_code)} · Missing Spare (Logged)</div>`).join('');
  return `<div class="between toolbar"><h1>Shift Handover</h1><div class="row">
    ${print('strip','Print Shift Change Strip (PDF)','primary') + print('walk','Print First-Hour Walk (PDF)')}</div></div>
    <div class="stack">
    ${stops ? `<h2 class="red-text">${icon('stop')} STOP NOW — Safety Stations Held</h2>${stops}` : ''}
    ${swaps ? `<h2 class="amber-text">${icon('swap')} Swap Paper at Handover</h2>${swaps}` : ''}
    ${!stops && !swaps ? '<h2 class="panel good">All clear!</h2>' : ''}
    ${missing ? `<section class="panel"><h2>Missing Spares Logged</h2>Does not block floor hooks${missing}</section>` : ''}</div>`;
}

const filters = {
  'All With Text': '', 'FORGE Rejects': 'forge', Placeholder: 'placeholder',
  'No Live Owner': 'no live owner', 'Other Version Exists': 'another version exists'
};
function source(p, compact = false) {
  const versions = p.competing_details?.length ? p.competing_details :
    (p.competing_ids || []).map(page_id => ({page_id}));
  const count = p.competing_text_count;
  const total = p.competing_total_count ?? versions.length;
  const versionLabel = count == null ? `${total} pages listed` :
    count > 0 ? `${count} text version${count === 1 ? '' : 's'}` :
    `${total} index page${total === 1 ? '' : 's'}`;
  const warnings = p.labels.map(l => {
    if (l === filters.Placeholder) return tag('Placeholder','warn','alert');
    if (l === filters['No Live Owner']) return tag('No Live Owner','danger','alert');
    if (l === filters['Other Version Exists']) return `<details class="versions">
      <summary>${tag(`Other Version Exists (${versionLabel})`,'warn','wiki')}</summary>
      <div class="version-list">${versions.map(v => {
        const text = [v.page_id, v.title, v.last_edited && 'Last edited ' + v.last_edited].filter(Boolean).join(' · ');
        return button('compare',text,v.page_id);
      }).join('')}</div>
      <div class="comparison" aria-live="polite"></div></details>`;
    return '';
  }).join('');
  return `<div><div class="source-title">${code(p.page_id)} <b>${esc(p.title)}</b></div>
    ${compact ? '' : `<p class="excerpt">${esc(p.text)}</p>
      <small>Last edited ${esc(p.last_edited || 'unknown')} · ${tag('Owner ' + (p.owner || 'unknown'),'neutral')}</small>`}
    ${warnings ? `<div class="row warnings">${warnings}</div>` : ''}</div>`;
}
function searchBox(id, value) {
  return `<label class="search">${icon('search',22)}<input type="search" id="${id}" aria-label="Find a Hollow page"
    placeholder="Find a page by title, text or ID" value="${esc(value)}"></label>`;
}
function hollow() {
  return `<div class="stack"><div><h1>The Hollow</h1>
    <p>Read-only copy of The Hollow. Never writes back during the season. Warnings use fixed rules — no AI.</p></div>
    <div id="stats" class="row"></div>${searchBox('search',query)}
    <div id="labels" class="row filters"></div><div class="stack" id="results" aria-live="polite"></div></div>`;
}
function findPages(q, filter = '', textOnly = true) {
  return request('/api/hollow?' + new URLSearchParams({q, label: filter, text_only: textOnly ? '1' : '0'}));
}
async function search(picking = false) {
  const results = $(picking ? '#choices' : '#results');
  const selected = picking ? '' : label;
  const term = picking ? $('#pick-search').value : query;
  const batch = ++generation;
  const forge = selected === 'forge';
  results.textContent = 'Looking up pages…';
  try {
    const { stats, items } = await findPages(forge ? 'FORGE' : term, forge ? '' : selected);
    if (batch !== generation || !results.isConnected) return;
    if (!picking) {
      $('#stats').innerHTML = [
        [stats.total_index,'Index Pages'], [stats.total_with_text,'With Text'], [stats.placeholders,'Placeholders'],
        [stats.no_live_owner,'No Live Owner'], [stats.another_version,'Competing Versions']
      ].map(([n,t]) => tag(Number(n).toLocaleString('en-US') + ' ' + t,'neutral')).join('');
      $('#labels').innerHTML = Object.entries(filters).map(([k,v]) => chip('label',k,selected === v)).join('');
    }
    const found = forge ? items.filter(p => /reject/i.test(p.title + ' ' + p.text)) : items;
    results.innerHTML = found.map(p => {
      const link = picking ? button('link','Link Page',p.page_id,'primary','wiki',detail.station_id) :
        role === tech ? button('choose','Link to Station…',p.page_id,'','wiki') : goRole(tech);
      return `<article class="${picking ? 'item' : 'panel'} source">${source(p,picking)}${link}</article>`;
    }).join('') || '<p>No matching pages. Try another title or ID.</p>';
  } catch (e) { if (batch === generation) results.textContent = e.message; }
}
async function compare(btn) {
  const box = btn.closest('details').querySelector('.comparison');
  const id = btn.dataset.value;
  box.dataset.page = id;
  box.textContent = 'Looking up page…';
  const { items } = await findPages(id,'',false);
  if (box.dataset.page !== id) return;
  const p = items.find(item => item.page_id === id);
  box.innerHTML = p ? `<p>${code(id)} ${esc(p.title)}</p><p>${esc(p.text || 'Index only. No text available.')}</p>` : 'No text available.';
}
function picker() {
  showModal('Link a Hollow Page', searchBox('pick-search','') +
    (detail.hollow_page_id ? button('link','Remove Link','','','close',detail.station_id) : '') +
    '<div id="choices" aria-live="polite"></div>');
  $('#pick-search').focus();
  search(true);
}
function choose(id) {
  showModal('Link ' + id + ' to Station', state.stations.map(s =>
    button('link',s.station_id + ' · ' + s.name,id,'','wiki',s.station_id)).join(''));
}

function dutyPanel() {
  return `<section class="panel"><h2>Role Duty Cover</h2>
    ${role !== admin ? goRole(admin) : ''}
    ${(state.duty_roles || []).map(r => `<div class="item between"><strong>${roleName(r.role)}</strong>
      <div class="row">${['active','deputy_active'].map((k,i) =>
        `<label class="tick"><input type="checkbox" data-duty="${k}" data-id="${esc(r.role)}"
          ${r[k] ? 'checked' : ''} ${role === admin ? '' : 'disabled'}>${i ? 'Deputy' : 'On duty'}</label>`).join('')}</div></div>`).join('')}</section>`;
}
function report(data) {
  const history = data.history_coverage;
  const value = cell => cell.suppressed ? tag(cell.display,'neutral','lock') : `<strong>${esc(cell.display)}</strong>`;
  return `<div class="stack">
    <div class="panel good between"><h1>${icon('shield',30)} Weekly Hall Snapshot · Equipment Only · Zero Elf Data</h1>
      ${code(data.snapshot_week)}</div>
    <div class="grid">${['verified_current','stop_card','unchecked'].map(key => {
      const cell = data.s2_coverage[key];
      return `<section class="panel metric"><h2>${esc(cell.label)}</h2>${value(cell)}</section>`;
    }).join('')}</div>
    <section class="panel"><div class="between"><h2>Stations with Verified History</h2>${value(history)}</div>
      ${history.suppressed ? '' : `<progress aria-label="Stations with Verified History" value="${Number(history.value)}" max="${Number(data.total_stations)}"></progress>`}</section>
    <section class="panel"><h2>${icon('shield')} Works Council Protections</h2>
      <ul><li>No elf records, names or shift times.</li><li>Counts under five and totals that reveal them stay hidden.</li>
      <li>One hall only. No comparisons between halls.</li></ul></section>
    <div class="pair"><section class="panel stack"><h2>${icon('lock')} Live Delivery Guardrails</h2>
      ${button('guards','Run Guardrail Check','','primary','shield')}<div id="checks" aria-live="polite"></div></section>
    ${dutyPanel()}</div></div>`;
}
async function guardrails() {
  const out = $('#checks');
  out.textContent = 'Checking…';
  const { checks, ok } = await request('/api/guardrails');
  const names = {
    'AF-E2': 'Confidentiality Marker Scan',
    'AF-E3': 'Allowed Database Tables & Fields',
    'AF-E4': 'Static AI & Network Scan',
    'AF-R2': 'Safety Wording in Sample PDF',
    'AF-E5': 'Mutation Controls (Safety, Tables, Imports)',
    'AF-R8': 'Small Counts Hidden in Sample Report',
    'AF-R9': 'Warning Labels on Sample Hollow Pages'
  };
  out.innerHTML = checks.map(check => {
    const pass = check.status === 'PASS';
    const id = check.gate;
    return `<div class="item between">${esc(id)} · ${esc(names[id] || check.name)}
      ${tag(pass ? 'PASS' : check.status === 'FAIL' ? 'FAIL' : 'Review',pass ? 'good' : 'warn')}</div>`;
  }).join('') + (ok ? '' : '<p>Some checks need attention.</p>');
}

async function render(screen = page, id = detail?.station_id) {
  clearTimeout(searchTimer);
  generation++;
  const [next, content] = await Promise.all([
    request('/api/state'),
    id ? request(stationPath(id)) : screen === 'Handover' ? request('/api/handover') :
      screen === 'Report' ? request('/api/report') : null
  ]);
  next.stations.sort((a,b) => a.station_id.localeCompare(b.station_id));
  state = next;
  page = screen;
  detail = id ? content : null;
  chromeBar();
  desk.innerHTML = warning() + (id ? workspace(detail) :
    page === 'Floor' ? floor() : page === 'Handover' ? handover(content) :
    page === 'Hollow' ? hollow() : report(content));
  if (page === 'Hollow') search();
}
async function navigate(screen, id = '') {
  await render(screen,id);
  focusDesk();
  window.scrollTo(0,0);
}
function focusDesk() {
  desk.focus({preventScroll:true});
}
async function changeRole(key) {
  const before = role;
  role = key;
  try { await render(); }
  catch (e) {
    role = before;
    $('#role').value = role;
    throw e;
  }
  focusDesk();
  notice(roleName(role) + ' · ' + state.roles.find(r => r.id === role).can_do);
}
async function save(path, body, message) {
  await request(path,body);
  if (modal.open) modal.close();
  try {
    if (path === '/api/reset') {
      role = tech;
      filter = 'All';
      query = label = '';
      await navigate('Floor');
    } else await render();
    notice(message);
  } catch {
    desk.innerHTML = retry('Saved. Refresh to see the latest cards.');
    detail = null;
  }
  focusDesk();
}
const update = (action, body, message, id = detail.station_id) =>
  save(stationPath(id) + '/' + action, body, message);
const retry = message => `<div class="panel stack"><p role="alert">${esc(message)}</p>${button('page','Refresh Floor','Floor')}</div>`;
async function run(fn) {
  if (loading) return;
  loading = true;
  document.body.setAttribute('aria-busy','true');
  try { await fn(); }
  catch (error) {
    if (!state) desk.innerHTML = retry('Cannot reach the hall office. Try again.');
    else notice(error.message);
  } finally {
    loading = false;
    document.body.removeAttribute('aria-busy');
  }
}

const commands = {
  page: screen => {
    if (screen === 'Floor' && !detail) filter = 'All';
    return navigate(screen);
  },
  station: id => navigate('Floor',id),
  filter: name => {
    filter = name;
    desk.innerHTML = warning() + floor();
    desk.querySelector('[aria-pressed=true]').focus({preventScroll:true});
  },
  print: printSheet, role: changeRole, close: () => modal.close(),
  classify: value => update('classify',{safety_class:value},'Safety class set'),
  hang: (_,id) => update('stop-card-hung',{},'Stop Card is up',id),
  swap: (issue_id,id) => update('swap-hook',{issue_id},'Paper swap recorded',id),
  fill: (spot,id) => update('swap-hook',{spot},'New card hung',id),
  missing: issue_id => update('unrecovered-spare',{issue_id,reason:'SPARE_MISSING'},'Missing Spare (Logged)'),
  edit: () => edit(detail), pull: pullDialog,
  add: () => {
    const list = $('#step-list');
    list.insertAdjacentHTML('beforeend',stepInput('',list.children.length));
    $('#step-list li:last-child input').focus();
    checkEdit(true);
  },
  remove: (_,id,btn) => {
    const list = $('#step-list');
    const row = btn.closest('li');
    const next = row.nextElementSibling || row.previousElementSibling;
    if (next) row.remove();
    else btn.previousElementSibling.value = '';
    [...list.children].forEach((li,i) => {
      li.querySelector('input').setAttribute('aria-label', 'Step ' + (i + 1));
      li.querySelector('button').setAttribute('aria-label', 'Remove step ' + (i + 1));
    });
    (next || row).querySelector('input').focus();
    checkEdit(true);
  },
  picker, choose, compare: (_,id,btn) => compare(btn),
  link: (value,id) => update('link-hollow',{hollow_page_id:value || null},
    value ? `${value} linked to ${id}` : 'Page unlinked',id),
  label: key => {
    label = filters[key];
    query = $('#search').value = '';
    clearTimeout(searchTimer);
    search();
  },
  guards: guardrails,
  reset: () => showModal('Reset Demo?', '<p>Replace all demo edits with the original hall cards?</p>' +
    button('restore','Reset Demo','','primary','reset')),
  restore: () => save('/api/reset',{},'Original cards restored')
};

document.addEventListener('click', event => {
  const btn = event.target.closest('button[data-do]');
  if (!btn) return;
  const {do:action, value, id} = btn.dataset;
  run(() => commands[action](value,id,btn));
});
document.addEventListener('change', ({target}) => {
  if (target.id === 'role') return run(() => changeRole(target.value));
  if (!target.dataset.duty) return;
  const r = state.duty_roles.find(r => r.role === target.dataset.id);
  const body = { active:r.active, deputy_active:r.deputy_active, [target.dataset.duty]:target.checked };
  target.checked = r[target.dataset.duty];
  run(() => save('/api/roles/' + encodeURIComponent(r.role) + '/duty',body,'Duty cover updated'));
});
document.addEventListener('input', ({target}) => {
  if (target.closest('#edit')) checkEdit(['step','checks'].includes(target.name));
  if (!['search','pick-search'].includes(target.id)) return;
  const picking = target.id === 'pick-search';
  if (!picking) {
    query = target.value;
    if (label === 'forge') label = '';
  }
  clearTimeout(searchTimer);
  generation++;
  $(picking ? '#choices' : '#results').textContent = 'Looking up pages…';
  searchTimer = setTimeout(() => search(picking),180);
});
modal.addEventListener('close',() => {
  clearTimeout(searchTimer);
  modal.replaceChildren();
  focusDesk();
});
modal.addEventListener('cancel',event => { if (loading) event.preventDefault(); });
modal.addEventListener('submit', async event => {
  event.preventDefault();
  if (loading) return;
  const form = event.target;
  const f = form.elements;
  const editing = form.id === 'edit';
  if (editing && $('#publish').disabled) return;
  if (!editing && !f.reason.value.trim()) return notice('Give a reason for the pull.');
  const body = editing ? {
    steps: [...modal.querySelectorAll('[name=step]')].map(input => input.value.trim()),
    pre_checks: f.checks.value.split('\n').map(line => line.trim()).filter(Boolean),
    change_note:f.change.value.trim(), hollow_page_id:detail.hollow_page_id ?? null,
    bench_run_confirmed:f.run.checked, safety_copy_confirmed:f.safe.checked, hang_now:f.hang.checked
  } : {reason:f.reason.value.trim(),october_no_verifier:f.october.checked};
  const submit = editing ? $('#publish') : form.querySelector('button');
  submit.disabled = true;
  form.setAttribute('aria-busy','true');
  form.inert = true;
  if (editing) checkEdit();
  await run(() => editing ? update('verify',body,'Revision verified and published') : update('pull',body,'Card pulled'));
  if (modal.open && form.isConnected) {
    form.inert = false;
    form.removeAttribute('aria-busy');
    if (editing) checkEdit();
    else submit.disabled = false;
  }
});

run(() => render());
