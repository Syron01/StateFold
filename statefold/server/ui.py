"""
StateFold — Autonomous AI Control Room (Live Hacker News Loop)
Snow-White (#FFFFFF) · Single Accent (#0052FF) · Projector-Scale · Zero Clutter
"""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>StateFold — Autonomous Control Room</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%230A0C10'/%3E%3Ctext x='14' y='47' font-family='Arial Black,sans-serif' font-size='40' font-weight='900' fill='%23FFFFFF'%3ES%3C/text%3E%3Crect x='44' y='37' width='10' height='10' fill='%230052FF'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Plus+Jakarta+Sans:wght@600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#FFFFFF;
  --surface:#F7F8FA;
  --line:#E3E6EC;
  --ink:#0A0C10;
  --muted:#5A6270;
  --accent:#0052FF;
  --accent-soft:#EDF3FF;

  --display:'Archivo Black',Impact,sans-serif;
  --sans:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --mono:'Space Mono',ui-monospace,monospace;
}

*{box-sizing:border-box;margin:0;padding:0}
html,body{
  width:100vw;
  height:100vh;
  overflow:hidden;
  background:var(--bg);
  color:var(--ink);
  font-family:var(--sans);
  font-weight:700;
  -webkit-font-smoothing:antialiased;
}

.shell{
  width:100vw;
  height:100vh;
  padding:22px 32px 24px;
  display:flex;
  flex-direction:column;
  gap:18px;
}

/* ── TOP BAR ─────────────────────────────────────────────────────── */
.topbar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:20px;
}
.brand{
  display:flex;
  align-items:center;
  gap:18px;
}
.logo{
  font-family:var(--display);
  font-size:40px;
  line-height:1;
  letter-spacing:-.045em;
  color:var(--ink);
  display:inline-flex;
  align-items:baseline;
}
.logo-dot{
  display:inline-block;
  width:10px;
  height:10px;
  background:var(--accent);
  margin-left:4px;
}
.source-tag{
  font-family:var(--mono);
  font-size:14px;
  font-weight:700;
  color:var(--accent);
  background:var(--accent-soft);
  padding:7px 14px;
  border-radius:999px;
  display:inline-flex;
  align-items:center;
  gap:9px;
}
.pulse{
  width:10px;
  height:10px;
  border-radius:50%;
  background:var(--accent);
  animation:pulse 1.4s infinite;
}
.pulse.paused{animation:none;opacity:.35}
@keyframes pulse{
  0%{box-shadow:0 0 0 0 rgba(0,82,255,.55)}
  70%{box-shadow:0 0 0 10px rgba(0,82,255,0)}
  100%{box-shadow:0 0 0 0 rgba(0,82,255,0)}
}

.controls{
  display:flex;
  align-items:center;
  gap:10px;
}
.btn{
  height:46px;
  padding:0 20px;
  border-radius:10px;
  border:2px solid var(--line);
  background:var(--bg);
  color:var(--ink);
  font-family:var(--mono);
  font-size:14px;
  font-weight:700;
  letter-spacing:.04em;
  text-transform:uppercase;
  cursor:pointer;
  transition:border-color .12s,background .12s,color .12s;
}
.btn:hover{border-color:var(--ink)}
.btn.primary{
  background:var(--accent);
  border-color:var(--accent);
  color:#FFFFFF;
}
.btn.primary:hover{opacity:.92}
.btn:disabled{opacity:.45;cursor:not-allowed}

/* ── 4 HUGE PROJECTOR KPI CARDS ─────────────────────────────────── */
.kpis{
  flex-shrink:0;
  display:grid;
  grid-template-columns:repeat(4,1fr);
  gap:16px;
}
.kpi{
  background:var(--surface);
  border:1.5px solid var(--line);
  border-radius:14px;
  padding:16px 22px;
  display:flex;
  flex-direction:column;
  gap:4px;
}
.kpi.accent{
  background:var(--accent-soft);
  border-color:var(--accent);
}
.kpi-lbl{
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  letter-spacing:.08em;
  text-transform:uppercase;
  color:var(--muted);
}
.kpi.accent .kpi-lbl{color:var(--accent)}
.kpi-val{
  font-family:var(--display);
  font-size:clamp(30px,3vw,44px);
  line-height:1.05;
  letter-spacing:-.03em;
  color:var(--ink);
  white-space:nowrap;
}
.kpi.accent .kpi-val{color:var(--accent)}
.kpi-sub{
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  color:var(--muted);
}

/* ── MAIN TWO-COLUMN CONTROL ROOM ───────────────────────────────── */
.main{
  flex:1;
  min-height:0;
  display:grid;
  grid-template-columns:1.38fr 1fr;
  gap:18px;
}
.panel{
  min-height:0;
  background:var(--bg);
  border:1.5px solid var(--line);
  border-radius:16px;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}
.panel-head{
  flex-shrink:0;
  padding:14px 22px;
  border-bottom:1.5px solid var(--line);
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  background:var(--surface);
}
.panel-title{
  font-family:var(--mono);
  font-size:14px;
  font-weight:700;
  letter-spacing:.08em;
  text-transform:uppercase;
  color:var(--ink);
}
.panel-meta{
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  color:var(--accent);
}

.tabs{display:flex;gap:8px}
.tab{
  padding:7px 14px;
  border-radius:8px;
  border:1.5px solid transparent;
  background:transparent;
  color:var(--muted);
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  letter-spacing:.06em;
  text-transform:uppercase;
  cursor:pointer;
}
.tab.active{
  background:var(--accent);
  color:#FFFFFF;
}

/* ── LEFT PANEL: AI OUTPUT + LIVE HN FEED ───────────────────────── */
.left-body{
  flex:1;
  min-height:0;
  padding:22px 24px;
  display:flex;
  flex-direction:column;
  gap:18px;
  overflow-y:auto;
}
.decision-box{
  padding:20px 22px;
  border-radius:14px;
  background:var(--surface);
  border-left:5px solid var(--accent);
  display:flex;
  flex-direction:column;
  gap:12px;
}
.decision-text{
  font-size:clamp(20px,1.75vw,25px);
  font-weight:800;
  line-height:1.38;
  color:var(--ink);
}
.action-line{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  padding-top:10px;
  border-top:1.5px solid var(--line);
  font-family:var(--mono);
  font-size:14px;
  font-weight:700;
  color:var(--accent);
  flex-wrap:wrap;
}

.feed-head{
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  letter-spacing:.08em;
  text-transform:uppercase;
  color:var(--muted);
}
.feed-list{
  display:flex;
  flex-direction:column;
  gap:8px;
}
.story{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:14px;
  padding:12px 16px;
  border:1.5px solid var(--line);
  border-radius:10px;
  background:var(--bg);
  text-decoration:none;
  color:var(--ink);
  transition:border-color .12s;
}
.story:hover{border-color:var(--accent)}
.story-title{
  font-size:16px;
  font-weight:800;
  line-height:1.3;
  overflow:hidden;
  text-overflow:ellipsis;
  white-space:nowrap;
}
.story-pts{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  color:var(--accent);
  background:var(--accent-soft);
  padding:4px 10px;
  border-radius:6px;
}

/* ── RIGHT PANEL: MEMORY / LEDGER / HANDS ───────────────────────── */
.right-body{
  flex:1;
  min-height:0;
  padding:18px 20px;
  display:flex;
  flex-direction:column;
  gap:10px;
  overflow-y:auto;
}
.row-item{
  padding:14px 16px;
  border-radius:10px;
  border:1.5px solid var(--line);
  background:var(--surface);
  display:flex;
  flex-direction:column;
  gap:4px;
}
.row-item.highlight{
  background:var(--accent-soft);
  border-color:var(--accent);
}
.row-item.dropped{
  opacity:.48;
  text-decoration:line-through;
}
.row-top{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  font-size:16px;
  font-weight:800;
  color:var(--ink);
}
.row-tag{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  color:var(--accent);
}
.row-sub{
  font-size:14px;
  font-weight:600;
  color:var(--muted);
}
</style>
</head>
<body>
<div class="shell">

  <!-- TOP BAR -->
  <header class="topbar">
    <div class="brand">
      <div class="logo">StateFold<span class="logo-dot"></span></div>
      <div class="source-tag">
        <span class="pulse" id="pulseDot"></span>
        <span id="loopLabel">AUTO-LOOP · news.ycombinator.com</span>
      </div>
    </div>

    <div class="controls">
      <button class="btn primary" id="toggleBtn">PAUSE</button>
      <button class="btn" id="stepBtn">NEXT</button>
      <button class="btn" id="resetBtn">RESET $0</button>
    </div>
  </header>

  <!-- 4 HUGE PROJECTOR KPIs -->
  <section class="kpis">
    <div class="kpi accent">
      <span class="kpi-lbl">TREASURY</span>
      <span class="kpi-val" id="kTreasury">$0.00</span>
      <span class="kpi-sub" id="kSaved">$0.00 client saved</span>
    </div>
    <div class="kpi">
      <span class="kpi-lbl">COMPRESSION</span>
      <span class="kpi-val" id="kRatio">—</span>
      <span class="kpi-sub" id="kTok">0 → 0 tok</span>
    </div>
    <div class="kpi">
      <span class="kpi-lbl">HUMAN HANDS</span>
      <span class="kpi-val" id="kHands">0 / 0</span>
      <span class="kpi-sub">HIRED / FIRED</span>
    </div>
    <div class="kpi">
      <span class="kpi-lbl">LIVE CYCLE</span>
      <span class="kpi-val" id="kCycle">#0</span>
      <span class="kpi-sub" id="kMs">waiting</span>
    </div>
  </section>

  <!-- TWO CLEAN PANELS -->
  <main class="main">

    <!-- LEFT: LIVE AI DECISION + LIVE HN STREAM -->
    <section class="panel">
      <div class="panel-head">
        <span class="panel-title">AUTONOMOUS AI DECISION</span>
        <span class="panel-meta" id="routeBadge">LIVE</span>
      </div>
      <div class="left-body">
        <div class="decision-box">
          <div class="decision-text" id="foldText">Starting live Hacker News loop...</div>
          <div class="action-line">
            <span id="actionLabel">Autonomous loop active</span>
            <span id="actionRev">+$0.00</span>
          </div>
        </div>

        <div class="feed-head">LIVE INGEST · news.ycombinator.com</div>
        <div class="feed-list" id="feedList"></div>
      </div>
    </section>

    <!-- RIGHT: MEMORY / LEDGER / HANDS -->
    <section class="panel">
      <div class="panel-head">
        <div class="tabs" id="rTabs">
          <button class="tab active" data-tab="memory">MEMORY</button>
          <button class="tab" data-tab="ledger">LEDGER</button>
          <button class="tab" data-tab="hands">HANDS</button>
        </div>
        <span class="panel-meta" id="rightCount">0</span>
      </div>
      <div class="right-body" id="rightBody"></div>
    </section>

  </main>
</div>

<script>
let running = true;
let busy = false;
let timer = null;
let activeTab = 'memory';
let lastState = { active: [], dropped: [], company: null };

function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

function renderRight() {
  const body = document.getElementById('rightBody');
  const cnt = document.getElementById('rightCount');

  if (activeTab === 'memory') {
    const act = lastState.active || [];
    const drp = lastState.dropped || [];
    cnt.textContent = `${act.length} ACTIVE`;
    if (!act.length && !drp.length) {
      body.innerHTML = '<div class="row-item"><div class="row-sub">Waiting for first live cycle...</div></div>';
      return;
    }
    let html = act.slice(-10).reverse().map(f => `
      <div class="row-item highlight">
        <div class="row-top"><span>+ ${esc(f)}</span><span class="row-tag">ADD</span></div>
      </div>
    `).join('');
    html += drp.slice(-4).reverse().map(f => `
      <div class="row-item dropped">
        <div class="row-top"><span>− ${esc(f)}</span><span class="row-tag">DROP</span></div>
      </div>
    `).join('');
    body.innerHTML = html;
  } else if (activeTab === 'ledger') {
    const evs = (lastState.company && lastState.company.events) || [];
    cnt.textContent = `${evs.length} EVENTS`;
    body.innerHTML = evs.slice(0, 12).map(ev => {
      const amt = ev.amount_usd > 0 ? `+$${Number(ev.amount_usd).toFixed(2)}` : (ev.amount_usd < 0 ? `-$${Math.abs(ev.amount_usd).toFixed(2)}` : ev.type);
      return `
        <div class="row-item ${ev.type === 'HIRE' || ev.type === 'FIRE' ? 'highlight' : ''}">
          <div class="row-top"><span>${esc(ev.title)}</span><span class="row-tag">${esc(amt)}</span></div>
          <div class="row-sub">${esc(ev.detail)}</div>
        </div>
      `;
    }).join('');
  } else {
    const hands = (lastState.company && lastState.company.human_hands) || [];
    cnt.textContent = `${hands.length} HUMANS`;
    body.innerHTML = hands.map(h => `
      <div class="row-item ${h.status === 'HIRED' ? 'highlight' : (h.status === 'FIRED' ? 'dropped' : '')}">
        <div class="row-top"><span>${esc(h.name)}</span><span class="row-tag">${esc(h.status)}</span></div>
        <div class="row-sub">${esc(h.role)} · ${esc(h.task)} · $${Number(h.pay_usd || 0).toFixed(2)}</div>
      </div>
    `).join('');
  }
}

document.querySelectorAll('#rTabs .tab').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('#rTabs .tab').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    activeTab = btn.dataset.tab;
    renderRight();
  });
});

function scheduleNext() {
  if (timer) clearTimeout(timer);
  if (!running) return;
  timer = setTimeout(() => {
    if (running && !busy) runTick();
  }, 5500);
}

async function runTick() {
  if (busy) return;
  busy = true;
  document.getElementById('stepBtn').disabled = true;
  document.getElementById('loopLabel').textContent = 'FOLDING LIVE · news.ycombinator.com';

  try {
    const res = await fetch('/v1/loop/tick', { method: 'POST' });
    const d = await res.json();
    if (!res.ok) throw new Error(d.detail || `HTTP ${res.status}`);

    const comp = d.company || {};
    lastState = {
      active: d.active_facts || [],
      dropped: d.dropped_facts || [],
      company: comp
    };

    document.getElementById('kTreasury').textContent = `$${Number(comp.treasury_usd || 0).toFixed(2)}`;
    document.getElementById('kSaved').textContent = `$${Number(comp.client_saved_usd || 0).toFixed(0)} client saved`;
    document.getElementById('kRatio').textContent = `${d.compression_ratio}×`;
    document.getElementById('kTok').textContent = `${Number(d.raw_tokens || 0).toLocaleString()} → ${Number(d.fold_tokens || 0).toLocaleString()} tok`;
    document.getElementById('kHands').textContent = `${comp.hands_hired || 0} / ${comp.hands_fired || 0}`;
    document.getElementById('kCycle').textContent = `#${d.cycle}`;
    document.getElementById('kMs').textContent = `${Math.round(d.latency_ms)} ms`;

    document.getElementById('foldText').textContent = (d.output && d.output.fold) || '';
    const ce = d.company_event || {};
    document.getElementById('actionLabel').textContent = (ce.action && ce.action.label) || 'Autonomous AI decision';
    document.getElementById('actionRev').textContent = `+$${Number(ce.revenue_usd || 0).toFixed(2)}`;
    const dec = (d.output && d.output.decision) || {};
    document.getElementById('routeBadge').textContent = `${(dec.tool || dec.route || 'AI').toUpperCase()} · ${Math.round((dec.confidence || 0) * 100)}%`;

    document.getElementById('feedList').innerHTML = (d.stories || []).map(s => `
      <a class="story" href="${esc(s.url)}" target="_blank" rel="noopener">
        <span class="story-title">${esc(s.title)}</span>
        <span class="story-pts">${s.points} pts</span>
      </a>
    `).join('');

    renderRight();
    document.getElementById('loopLabel').textContent = running ? 'AUTO-LOOP · news.ycombinator.com' : 'PAUSED · news.ycombinator.com';
  } catch (err) {
    document.getElementById('foldText').textContent = `Loop error: ${err.message}`;
  } finally {
    busy = false;
    document.getElementById('stepBtn').disabled = false;
    scheduleNext();
  }
}

document.getElementById('toggleBtn').addEventListener('click', () => {
  running = !running;
  document.getElementById('toggleBtn').textContent = running ? 'PAUSE' : 'START';
  document.getElementById('pulseDot').classList.toggle('paused', !running);
  document.getElementById('loopLabel').textContent = running ? 'AUTO-LOOP · news.ycombinator.com' : 'PAUSED · news.ycombinator.com';
  if (running) scheduleNext();
  else if (timer) clearTimeout(timer);
});

document.getElementById('stepBtn').addEventListener('click', () => runTick());

document.getElementById('resetBtn').addEventListener('click', async () => {
  if (timer) clearTimeout(timer);
  const r = await fetch('/v1/company/reset', { method: 'POST' });
  const comp = r.ok ? await r.json() : null;
  lastState = { active: [], dropped: [], company: comp };
  document.getElementById('kTreasury').textContent = '$0.00';
  document.getElementById('kSaved').textContent = '$0 client saved';
  document.getElementById('kRatio').textContent = '—';
  document.getElementById('kTok').textContent = '0 → 0 tok';
  document.getElementById('kHands').textContent = '0 / 0';
  document.getElementById('kCycle').textContent = '#0';
  document.getElementById('kMs').textContent = 'reset';
  document.getElementById('foldText').textContent = 'Reset to $0.00. Next live cycle starting...';
  renderRight();
  if (running) scheduleNext();
});

// Auto-start live loop immediately on load
renderRight();
runTick();
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
