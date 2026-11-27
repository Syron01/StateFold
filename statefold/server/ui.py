"""
StateFold — Minimalist Live Memory Automation Control Room
90-60-10 Space Gray & Soft Gray · ZERO Blue · EN/TR Language Switch · Live Hacker News ADD/DROP Engine
"""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>StateFold — Live Memory Automation</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23111214'/%3E%3Ctext x='14' y='47' font-family='Arial Black,sans-serif' font-size='40' font-weight='900' fill='%23F2F3F5'%3ES%3C/text%3E%3Crect x='44' y='37' width='10' height='10' fill='%23F2F3F5'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
/* 90-60-10 Neutral Space Gray + Soft Gray (ZERO BLUE) */
:root{
  --bg-90:#111214;        /* 90% Space Gray canvas */
  --surf-60:#1A1B1E;      /* 60% Soft Space Gray card */
  --surf-hi:#232529;      /* Elevated soft gray */
  --line:#2E3035;         /* Subtle neutral hairline */
  --accent-10:#F2F3F5;    /* 10% Crisp Titanium White accent */
  --ink:#ECEEEF;
  --muted:#8E9196;
  --dim:#5B5E64;

  --display:'Archivo Black',Impact,sans-serif;
  --sans:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --mono:'Space Mono',ui-monospace,monospace;
}

*{box-sizing:border-box;margin:0;padding:0}
html,body{
  width:100vw;
  height:100vh;
  overflow:hidden;
  background:var(--bg-90);
  color:var(--ink);
  font-family:var(--sans);
  font-weight:600;
  -webkit-font-smoothing:antialiased;
}

.shell{
  width:100vw;
  height:100vh;
  padding:22px 32px 24px;
  display:flex;
  flex-direction:column;
  gap:16px;
}

/* ── TOP BAR ─────────────────────────────────────────────────────── */
.topbar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:18px;
}
.brand{
  display:flex;
  align-items:center;
  gap:16px;
}
.logo{
  font-family:var(--display);
  font-size:36px;
  line-height:1;
  letter-spacing:-.045em;
  color:var(--accent-10);
  display:inline-flex;
  align-items:baseline;
}
.logo-dot{
  display:inline-block;
  width:9px;
  height:9px;
  background:var(--accent-10);
  margin-left:4px;
}
.live-pill{
  display:inline-flex;
  align-items:center;
  gap:9px;
  padding:6px 14px;
  border-radius:999px;
  background:var(--surf-60);
  border:1px solid var(--line);
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  color:var(--muted);
}
.dot{
  width:9px;
  height:9px;
  border-radius:50%;
  background:var(--accent-10);
  animation:blink 1.5s infinite;
}
.dot.off{animation:none;opacity:.25}
@keyframes blink{
  0%,100%{opacity:1}
  50%{opacity:.25}
}

.top-right{
  display:flex;
  align-items:center;
  gap:10px;
}
.lang-switch{
  display:inline-flex;
  background:var(--surf-60);
  border:1px solid var(--line);
  border-radius:10px;
  padding:3px;
  gap:3px;
}
.lang-btn{
  border:none;
  background:transparent;
  color:var(--muted);
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  padding:7px 13px;
  border-radius:7px;
  cursor:pointer;
}
.lang-btn.active{
  background:var(--accent-10);
  color:var(--bg-90);
}

.btn{
  height:42px;
  padding:0 18px;
  border-radius:10px;
  border:1px solid var(--line);
  background:var(--surf-60);
  color:var(--ink);
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  letter-spacing:.05em;
  text-transform:uppercase;
  cursor:pointer;
  transition:background .12s,border-color .12s;
}
.btn:hover{background:var(--surf-hi);border-color:var(--muted)}
.btn.primary{
  background:var(--accent-10);
  border-color:var(--accent-10);
  color:var(--bg-90);
}
.btn.primary:hover{opacity:.9}
.btn:disabled{opacity:.4;cursor:not-allowed}

/* ── AUTOMATION RULE BAR ────────────────────────────────────────── */
.rule-bar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  gap:12px;
  padding:10px 14px;
  border-radius:14px;
  background:var(--surf-60);
  border:1px solid var(--line);
}
.rule-tag{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
  letter-spacing:.08em;
  text-transform:uppercase;
  color:var(--muted);
  padding:6px 10px;
  border-radius:7px;
  background:var(--surf-hi);
}
.rule-input{
  flex:1;
  min-width:0;
  height:44px;
  border:none;
  background:transparent;
  color:var(--accent-10);
  font-family:var(--sans);
  font-size:20px;
  font-weight:700;
  outline:none;
}
.rule-input::placeholder{color:var(--dim)}

/* ── 4 MINIMAL KPI STRIP ────────────────────────────────────────── */
.kpis{
  flex-shrink:0;
  display:grid;
  grid-template-columns:repeat(4,1fr);
  gap:14px;
}
.kpi{
  background:var(--surf-60);
  border:1px solid var(--line);
  border-radius:14px;
  padding:14px 20px;
  display:flex;
  flex-direction:column;
  gap:3px;
}
.kpi-lbl{
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
  letter-spacing:.08em;
  text-transform:uppercase;
  color:var(--muted);
}
.kpi-val{
  font-family:var(--display);
  font-size:clamp(28px,2.7vw,38px);
  line-height:1.05;
  letter-spacing:-.03em;
  color:var(--accent-10);
}
.kpi-sub{
  font-family:var(--mono);
  font-size:12px;
  color:var(--muted);
}

/* ── MAIN TWO PANELS ────────────────────────────────────────────── */
.main{
  flex:1;
  min-height:0;
  display:grid;
  grid-template-columns:1.25fr 1fr;
  gap:16px;
}
.panel{
  min-height:0;
  background:var(--surf-60);
  border:1px solid var(--line);
  border-radius:16px;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}
.panel-head{
  flex-shrink:0;
  padding:14px 20px;
  border-bottom:1px solid var(--line);
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
}
.panel-title{
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  letter-spacing:.08em;
  text-transform:uppercase;
  color:var(--accent-10);
}
.panel-meta{
  font-family:var(--mono);
  font-size:12.5px;
  color:var(--muted);
}

.list{
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:16px 18px;
  display:flex;
  flex-direction:column;
  gap:9px;
}

/* ── MEMORY ROWS (ADD / DROP) ───────────────────────────────────── */
.mem-row{
  padding:14px 16px;
  border-radius:11px;
  background:var(--surf-hi);
  border-left:4px solid var(--accent-10);
  display:flex;
  flex-direction:column;
  gap:5px;
  animation:fadeIn .28s ease;
}
.mem-row.drop{
  background:transparent;
  border:1px solid var(--line);
  border-left:4px solid var(--dim);
  opacity:.52;
}
.mem-row.drop .mem-text{text-decoration:line-through;color:var(--muted)}
@keyframes fadeIn{
  from{opacity:0;transform:translateY(-6px)}
  to{opacity:1;transform:translateY(0)}
}
.mem-top{
  display:flex;
  align-items:flex-start;
  justify-content:space-between;
  gap:12px;
}
.mem-text{
  font-size:17px;
  font-weight:700;
  line-height:1.35;
  color:var(--accent-10);
  text-decoration:none;
}
.mem-text:hover{text-decoration:underline}
.mem-badge{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  padding:3px 9px;
  border-radius:6px;
  background:var(--accent-10);
  color:var(--bg-90);
}
.mem-row.drop .mem-badge{
  background:var(--surf-hi);
  color:var(--muted);
}
.mem-sub{
  font-family:var(--mono);
  font-size:12px;
  color:var(--muted);
}

/* ── LIVE HN FEED ROWS ──────────────────────────────────────────── */
.story{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:14px;
  padding:12px 15px;
  border-radius:10px;
  background:var(--bg-90);
  border:1px solid var(--line);
  text-decoration:none;
  color:var(--ink);
  transition:border-color .12s;
}
.story.matched{
  border-color:var(--accent-10);
  background:var(--surf-hi);
}
.story:hover{border-color:var(--muted)}
.story-title{
  font-size:15.5px;
  font-weight:700;
  line-height:1.3;
  overflow:hidden;
  text-overflow:ellipsis;
  white-space:nowrap;
}
.story-pts{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
  color:var(--muted);
}
.story.matched .story-pts{color:var(--accent-10)}

.empty{
  padding:24px 8px;
  font-family:var(--mono);
  font-size:14px;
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
      <div class="live-pill">
        <span class="dot" id="liveDot"></span>
        <span id="statusTxt">LIVE · news.ycombinator.com</span>
      </div>
    </div>

    <div class="top-right">
      <div class="lang-switch" id="langSwitch">
        <button class="lang-btn" data-lang="en">EN</button>
        <button class="lang-btn active" data-lang="tr">TR</button>
      </div>
      <button class="btn primary" id="toggleBtn">DURDUR</button>
      <button class="btn" id="resetBtn">SIFIRLA</button>
    </div>
  </header>

  <!-- NATURAL-LANGUAGE AUTOMATION RULE BAR -->
  <section class="rule-bar">
    <span class="rule-tag" id="ruleLbl">OTOMASYON</span>
    <input id="ruleInput" class="rule-input" type="text" value="Hacker News'te yapay zeka ile ilgili olanları hafızama ekle" />
    <button class="btn primary" id="applyBtn">UYGULA</button>
  </section>

  <!-- 4 MINIMAL KPIs -->
  <section class="kpis">
    <div class="kpi">
      <span class="kpi-lbl" id="lblActive">AKTİF HAFIZA</span>
      <span class="kpi-val" id="kActive">0</span>
      <span class="kpi-sub" id="kSubActive">canlı eşleşen</span>
    </div>
    <div class="kpi">
      <span class="kpi-lbl" id="lblDropped">SİLİNEN (DROP)</span>
      <span class="kpi-val" id="kDropped">0</span>
      <span class="kpi-sub" id="kSubDropped">güncellenen / düşen</span>
    </div>
    <div class="kpi">
      <span class="kpi-lbl" id="lblRatio">SIKIŞTIRMA</span>
      <span class="kpi-val" id="kRatio">—</span>
      <span class="kpi-sub" id="kTok">0 → 0 tok</span>
    </div>
    <div class="kpi">
      <span class="kpi-lbl" id="lblCycle">DÖNGÜ</span>
      <span class="kpi-val" id="kCycle">#0</span>
      <span class="kpi-sub" id="kMs">—</span>
    </div>
  </section>

  <!-- TWO CLEAN PANELS -->
  <main class="main">

    <!-- LEFT: LIVE MEMORY (ADD / DROP) -->
    <section class="panel">
      <div class="panel-head">
        <span class="panel-title" id="memTitle">CANLI HAFIZA (ADD / DROP)</span>
        <span class="panel-meta" id="aiNote">—</span>
      </div>
      <div class="list" id="memList"></div>
    </section>

    <!-- RIGHT: LIVE HACKER NEWS FEED -->
    <section class="panel">
      <div class="panel-head">
        <span class="panel-title">CANLI AKIŞ · news.ycombinator.com</span>
        <span class="panel-meta" id="feedMeta">0</span>
      </div>
      <div class="list" id="feedList"></div>
    </section>

  </main>
</div>

<script>
const I18N = {
  tr: {
    ruleLbl: 'OTOMASYON',
    apply: 'UYGULA',
    pause: 'DURDUR',
    start: 'BAŞLAT',
    reset: 'SIFIRLA',
    lblActive: 'AKTİF HAFIZA',
    subActive: 'canlı eşleşen',
    lblDropped: 'SİLİNEN (DROP)',
    subDropped: 'güncellenen / düşen',
    lblRatio: 'SIKIŞTIRMA',
    lblCycle: 'DÖNGÜ',
    memTitle: 'CANLI HAFIZA (ADD / DROP)',
    scanning: 'TARANIYOR · news.ycombinator.com',
    live: 'CANLI · news.ycombinator.com',
    paused: 'DURAKLATILDI',
    empty: 'Canlı Hacker News taranıyor...',
    defaultRule: "Hacker News'te yapay zeka ile ilgili olanları hafızama ekle"
  },
  en: {
    ruleLbl: 'AUTOMATION',
    apply: 'APPLY',
    pause: 'PAUSE',
    start: 'START',
    reset: 'RESET',
    lblActive: 'ACTIVE MEMORY',
    subActive: 'live matched',
    lblDropped: 'DROPPED',
    subDropped: 'updated / expired',
    lblRatio: 'COMPRESSION',
    lblCycle: 'CYCLE',
    memTitle: 'LIVE MEMORY (ADD / DROP)',
    scanning: 'SCANNING · news.ycombinator.com',
    live: 'LIVE · news.ycombinator.com',
    paused: 'PAUSED',
    empty: 'Scanning live Hacker News...',
    defaultRule: 'Add AI-related stories from Hacker News to my memory'
  }
};

let lang = 'tr';
let running = true;
let busy = false;
let timer = null;

function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

function applyLang(newLang) {
  const prevDefault = I18N[lang].defaultRule;
  lang = newLang;
  const t = I18N[lang];
  document.querySelectorAll('.lang-btn').forEach(b => b.classList.toggle('active', b.dataset.lang === lang));
  document.getElementById('ruleLbl').textContent = t.ruleLbl;
  document.getElementById('applyBtn').textContent = t.apply;
  document.getElementById('toggleBtn').textContent = running ? t.pause : t.start;
  document.getElementById('resetBtn').textContent = t.reset;
  document.getElementById('lblActive').textContent = t.lblActive;
  document.getElementById('kSubActive').textContent = t.subActive;
  document.getElementById('lblDropped').textContent = t.lblDropped;
  document.getElementById('kSubDropped').textContent = t.subDropped;
  document.getElementById('lblRatio').textContent = t.lblRatio;
  document.getElementById('lblCycle').textContent = t.lblCycle;
  document.getElementById('memTitle').textContent = t.memTitle;
  document.getElementById('statusTxt').textContent = running ? t.live : t.paused;

  const inp = document.getElementById('ruleInput');
  if (inp.value.trim() === prevDefault) {
    inp.value = t.defaultRule;
  }
}

document.querySelectorAll('.lang-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    applyLang(btn.dataset.lang);
    if (!busy) runTick();
  });
});

function scheduleNext() {
  if (timer) clearTimeout(timer);
  if (!running) return;
  timer = setTimeout(() => {
    if (running && !busy) runTick();
  }, 5000);
}

function renderData(d) {
  const active = d.active || [];
  const dropped = d.dropped || [];
  const stories = d.live_stories || [];
  const activeIds = new Set(active.map(x => String(x.id)));

  document.getElementById('kActive').textContent = active.length;
  document.getElementById('kDropped').textContent = dropped.length;
  document.getElementById('kRatio').textContent = `${d.compression_ratio}×`;
  document.getElementById('kTok').textContent = `${Number(d.raw_tokens || 0).toLocaleString()} → ${Number(d.fold_tokens || 0).toLocaleString()} tok`;
  document.getElementById('kCycle').textContent = `#${d.cycle}`;
  document.getElementById('kMs').textContent = `${Math.round(d.latency_ms)} ms`;
  document.getElementById('aiNote').textContent = d.summary || '—';

  const memEl = document.getElementById('memList');
  if (!active.length && !dropped.length) {
    memEl.innerHTML = `<div class="empty">${esc(I18N[lang].empty)}</div>`;
  } else {
    let html = [...active].reverse().map(m => `
      <div class="mem-row">
        <div class="mem-top">
          <a class="mem-text" href="${esc(m.url)}" target="_blank" rel="noopener">+ ${esc(m.fact)}</a>
          <span class="mem-badge">ADD · #${m.cycle}</span>
        </div>
        <div class="mem-sub">${esc(m.title)}</div>
      </div>
    `).join('');
    html += dropped.slice(0, 8).map(dr => `
      <div class="mem-row drop">
        <div class="mem-top">
          <span class="mem-text">− ${esc(dr.fact)}</span>
          <span class="mem-badge">DROP · ${esc(dr.reason)}</span>
        </div>
      </div>
    `).join('');
    memEl.innerHTML = html;
  }

  document.getElementById('feedMeta').textContent = `${stories.length} LIVE`;
  document.getElementById('feedList').innerHTML = stories.map(s => {
    const isMatch = activeIds.has(String(s.id));
    return `
      <a class="story ${isMatch ? 'matched' : ''}" href="${esc(s.url)}" target="_blank" rel="noopener">
        <span class="story-title">${isMatch ? '● ' : ''}${esc(s.title)}</span>
        <span class="story-pts">${s.points} pts · ${s.comments}c</span>
      </a>
    `;
  }).join('');
}

async function runTick() {
  if (busy) return;
  const rule = document.getElementById('ruleInput').value.trim();
  if (!rule) return;

  busy = true;
  document.getElementById('applyBtn').disabled = true;
  document.getElementById('statusTxt').textContent = I18N[lang].scanning;

  try {
    const res = await fetch('/v1/automate/tick', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ rule, lang })
    });
    const d = await res.json();
    if (!res.ok) throw new Error(d.detail || `HTTP ${res.status}`);
    renderData(d);
    document.getElementById('statusTxt').textContent = running ? I18N[lang].live : I18N[lang].paused;
  } catch (err) {
    document.getElementById('aiNote').textContent = err.message;
  } finally {
    busy = false;
    document.getElementById('applyBtn').disabled = false;
    scheduleNext();
  }
}

document.getElementById('applyBtn').addEventListener('click', () => {
  if (timer) clearTimeout(timer);
  runTick();
});
document.getElementById('ruleInput').addEventListener('keydown', (e) => {
  if (e.key === 'Enter') document.getElementById('applyBtn').click();
});

document.getElementById('toggleBtn').addEventListener('click', () => {
  running = !running;
  document.getElementById('toggleBtn').textContent = running ? I18N[lang].pause : I18N[lang].start;
  document.getElementById('liveDot').classList.toggle('off', !running);
  document.getElementById('statusTxt').textContent = running ? I18N[lang].live : I18N[lang].paused;
  if (running) scheduleNext();
  else if (timer) clearTimeout(timer);
});

document.getElementById('resetBtn').addEventListener('click', async () => {
  if (timer) clearTimeout(timer);
  await fetch('/v1/automate/reset', { method: 'POST' });
  document.getElementById('kActive').textContent = '0';
  document.getElementById('kDropped').textContent = '0';
  document.getElementById('kRatio').textContent = '—';
  document.getElementById('kTok').textContent = '0 → 0 tok';
  document.getElementById('kCycle').textContent = '#0';
  document.getElementById('kMs').textContent = '—';
  document.getElementById('memList').innerHTML = `<div class="empty">${esc(I18N[lang].empty)}</div>`;
  if (running) runTick();
});

// Init
applyLang('tr');
runTick();
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
