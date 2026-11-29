/* ═══════════════════════════════════════════════════════════════
   FOOTBALL INTEL — depth charts
   Reads depth_charts/latest.json (refreshed by the data workflow) and the
   most recent injuries/wkNN.json, and draws a team's depth chart with
   injury tags. Nothing to rebuild. Shared by teams.html and games.html.
   ═══════════════════════════════════════════════════════════════ */
const DC_OFF = ['QB','RB','FB','WR','TE','LT','LG','C','RG','RT'];
const DC_DEF = {
  '4-3': ['LDE','LDT','RDT','RDE','WLB','MLB','SLB','LCB','SS','FS','RCB','NB'],
  '3-4': ['LDE','NT','RDE','WLB','LILB','RILB','SLB','LCB','SS','FS','RCB','NB']
};
const DC_ST = ['PK','P','H','LS','PR','KR'];
const DC_DEPTH = { QB:2, RB:3, FB:1, WR:4, TE:3, KR:2, PR:2 };   // others show 3
let DC_DATA = null, DC_INJ = {};

(function(){
  const css = `
  .dc{display:grid;gap:14px}
  .dc-asof{font-family:var(--font-mono);font-size:10px;color:var(--text-dim);letter-spacing:.04em}
  .dc-sec{font-family:var(--font-mono);font-size:8.5px;letter-spacing:.18em;text-transform:uppercase;
    color:var(--text-dim);padding:10px 0 4px;border-bottom:1px solid var(--hairline)}
  .dc-row{display:flex;gap:10px;align-items:baseline;padding:6px 0;border-bottom:1px solid var(--hairline)}
  .dc-row:last-child{border-bottom:0}
  .dc-pos{flex:none;width:34px;font-family:var(--font-mono);font-size:10px;font-weight:700;color:var(--primary);letter-spacing:.06em}
  .dc-names{display:flex;flex-wrap:wrap;gap:3px 12px;min-width:0}
  .dc-n{font-size:12.5px;color:var(--text-mid);white-space:nowrap}
  .dc-n.s1{color:var(--text);font-weight:700}
  .dc-inj{font-style:normal;font-family:var(--font-mono);font-size:8px;font-weight:700;letter-spacing:.08em;
    border-radius:3px;padding:1px 4px;margin-left:5px;vertical-align:middle;border:1px solid}
  .dc-inj.out{color:var(--accent-red);border-color:rgba(248,113,113,.45);background:rgba(248,113,113,.1)}
  .dc-inj.dbt{color:var(--accent-orange);border-color:rgba(251,146,60,.45);background:rgba(251,146,60,.1)}
  .dc-inj.q{color:var(--accent-gold);border-color:rgba(250,204,21,.4);background:rgba(250,204,21,.1)}
  .dc-cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(330px,100%),1fr));gap:18px}
  .dc-colhead{display:flex;align-items:center;gap:8px;font-family:var(--font-display);font-weight:700;font-size:14px;margin-bottom:2px}
  .dc-sub{display:flex;gap:6px;margin:0 0 12px}
  .dc-sub button{font-family:var(--font-mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;
    background:var(--surface2);color:var(--text-mid);border:1px solid var(--border);border-radius:6px;padding:6px 10px;cursor:pointer}
  .dc-sub button[aria-pressed="true"]{color:var(--primary);border-color:var(--primary)}
  `;
  const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s);
})();

const dcPad = n => String(n).padStart(2, '0');

async function dcLoad(week){
  if (!DC_DATA){
    try {
      const r = await fetch('depth_charts/latest.json', { cache: 'no-store' });
      if (r.ok) DC_DATA = await r.json();
    } catch (e){ console.error('depth_charts/latest.json failed to load:', e); }
  }
  // newest injury report at or before `week` (falls back up to 3 weeks)
  DC_INJ = {};
  for (let w = week; w >= Math.max(1, week - 3); w--){
    try {
      const r = await fetch(`injuries/wk${dcPad(w)}.json`, { cache: 'no-store' });
      if (!r.ok) continue;
      for (const p of ((await r.json()).players || [])) DC_INJ[p.gsis_id] = p;
      break;
    } catch (e){ /* try an earlier week */ }
  }
  return DC_DATA;
}

function dcTag(gsis){
  const i = DC_INJ[gsis]; if (!i) return '';
  const s = (i.report_status || '').trim().toLowerCase();
  if (/^(out|ir|injured reserve)$/.test(s)) return `<i class="dc-inj out" title="${esc(i.report_primary_injury||'')}">OUT</i>`;
  if (s === 'doubtful') return `<i class="dc-inj dbt" title="${esc(i.report_primary_injury||'')}">D</i>`;
  if (s === 'questionable') return `<i class="dc-inj q" title="${esc(i.report_primary_injury||'')}">Q</i>`;
  return '';
}

function dcRows(rows, order){
  const by = {};
  rows.forEach(p => (by[p.pos_abb] = by[p.pos_abb] || []).push(p));
  return order.filter(k => by[k]).map(k => {
    const list = by[k].sort((a, b) => a.pos_rank - b.pos_rank).slice(0, DC_DEPTH[k] || 3);
    return `<div class="dc-row"><span class="dc-pos">${k}</span><div class="dc-names">` +
      list.map((p, i) => `<span class="dc-n${i === 0 ? ' s1' : ''}">${esc(p.name)}${dcTag(p.gsis_id)}</span>`).join('') +
      `</div></div>`;
  }).join('');
}

/* One team's depth chart (offense / defense / special teams). */
function dcTeamHTML(team){
  if (!DC_DATA) return `<div class="empty">No depth chart data yet.</div>`;
  const rows = DC_DATA.teams[team] || [];
  if (!rows.length) return `<div class="empty">No depth chart found for this team.</div>`;
  const off = rows.filter(p => p.pos_group === '3WR 1TE' || /offense/i.test(p.pos_group));
  const defAll = rows.filter(p => /D$/.test(p.pos_group));
  const is34 = defAll.filter(p => /3-4/.test(p.pos_group)).length > defAll.filter(p => /4-3/.test(p.pos_group)).length;
  const def = defAll.filter(p => is34 ? /3-4/.test(p.pos_group) : /4-3/.test(p.pos_group));
  const st = rows.filter(p => p.pos_group === 'Special Teams');
  return `<div class="dc">
    <div><div class="dc-sec">Offense</div>${dcRows(off, DC_OFF)}</div>
    <div><div class="dc-sec">Defense · base ${is34 ? '3-4' : '4-3'}</div>${dcRows(def, DC_DEF[is34 ? '3-4' : '4-3'])}</div>
    <div><div class="dc-sec">Special Teams</div>${dcRows(st, DC_ST)}</div>
  </div>`;
}

function dcAsOf(){
  if (!DC_DATA || !DC_DATA.as_of) return '';
  const d = new Date(DC_DATA.as_of);
  const when = isNaN(d) ? DC_DATA.as_of : d.toLocaleDateString(undefined, { month:'short', day:'numeric' });
  return `<div class="dc-asof">Current depth chart · updated ${esc(when)} · <i class="dc-inj out">OUT</i> <i class="dc-inj dbt">D</i> <i class="dc-inj q">Q</i> = latest injury report</div>`;
}
