"""
StateFold LLC — Autonomous AI-Run Company ("Hands Off" Delaware LLC)
Bold Editorial Paper + Midnight Dock · Full-Screen 100vw x 100vh · 100% English
"""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>StateFold LLC — Autonomous AI Context Company</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='10' fill='%230B1220'/%3E%3Ctext x='14' y='47' font-family='Impact,Arial Black,sans-serif' font-size='40' font-weight='900' fill='%23F2F5FA'%3ES%3C/text%3E%3Crect x='43' y='37' width='10' height='10' fill='%239B233C'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Plus+Jakarta+Sans:wght@600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{
  --paper:#E0E3E9;
  --paper-hi:#ECEFF4;
  --ink:#111726;
  --ink-2:#2E374A;
  --ink-3:#586278;
  --rule:#1B2438;

  --midnight-0:#090F1D;
  --midnight-1:#101A2F;
  --midnight-2:#1A2847;
  --midnight-ink:#F2F6FF;
  --ice:#7CC4FF;
  --crimson:#9B233C;
  --green:#136A44;
  --green-bg:#DAF3E6;
  --red:#9B233C;
  --red-bg:#F8DFE5;
  --amber:#8A5600;
  --amber-bg:#FCECC9;

  --display:'Archivo Black',Impact,sans-serif;
  --sans:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --mono:'Space Mono',ui-monospace,monospace;
}

*{box-sizing:border-box;margin:0;padding:0}
html,body{
  width:100vw;
  height:100vh;
  overflow:hidden;
  background:var(--paper);
  color:var(--ink);
  font-family:var(--sans);
  font-weight:700;
  font-size:14px;
  line-height:1.45;
  -webkit-font-smoothing:antialiased;
}
body::before{
  content:'';
  position:fixed;
  inset:0;
  pointer-events:none;
  z-index:0;
  background:
    radial-gradient(circle at 12% 0%,rgba(255,255,255,.55),transparent 42%),
    radial-gradient(circle at 88% 100%,rgba(16,26,47,.07),transparent 46%);
}

.page{
  position:relative;
  z-index:1;
  width:100vw;
  height:100vh;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}

/* ── HEADER ─────────────────────────────────────────────────────── */
.hero{
  flex-shrink:0;
  padding:14px 24px 10px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:16px;
}
.brand-block{
  display:flex;
  flex-direction:column;
  gap:3px;
  min-width:0;
}
.brand-row{
  display:flex;
  align-items:baseline;
  gap:12px;
  flex-wrap:wrap;
}
.hero-title{
  display:inline-flex;
  align-items:baseline;
  font-family:var(--display);
  font-size:clamp(34px,3.6vw,50px);
  line-height:.92;
  letter-spacing:-.045em;
  color:var(--ink);
  user-select:none;
}
.hero-dot{
  display:inline-block;
  width:.22em;
  height:.22em;
  background:var(--crimson);
  margin-left:.05em;
  transform:translateY(.01em);
}
.llc-pill{
  font-family:var(--mono);
  font-size:10px;
  font-weight:700;
  letter-spacing:.06em;
  text-transform:uppercase;
  padding:3px 9px;
  border-radius:4px;
  background:var(--midnight-1);
  color:var(--ice);
  white-space:nowrap;
}
.eli5{
  font-size:12px;
  font-weight:800;
  color:var(--ink-2);
  white-space:nowrap;
  overflow:hidden;
  text-overflow:ellipsis;
  max-width:680px;
}

.hud{
  display:flex;
  align-items:center;
  gap:8px;
  flex-wrap:wrap;
  justify-content:flex-end;
}
.hud-box{
  display:inline-flex;
  align-items:center;
  gap:7px;
  padding:7px 11px;
  border:2px solid var(--rule);
  border-radius:8px;
  background:var(--paper-hi);
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  white-space:nowrap;
}
.hud-box.treasury{
  background:var(--midnight-0);
  color:var(--midnight-ink);
  border-color:var(--midnight-2);
}
.hud-box.treasury .val{color:#5CE8A0;font-size:13px}
.hud-lbl{font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;opacity:.72}
.hud-ratio{
  padding:2px 7px;
  border-radius:4px;
  background:var(--midnight-1);
  color:var(--midnight-ink);
  font-size:11px;
}
.hud-ms{color:var(--ink-3);font-size:11px}
.demo-btn{
  border:2px solid var(--midnight-0);
  background:var(--midnight-0);
  color:var(--ice);
  border-radius:8px;
  padding:7px 11px;
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  cursor:pointer;
  text-transform:uppercase;
  letter-spacing:.05em;
}
.demo-btn:hover{background:var(--midnight-2);color:#fff}
.demo-btn:disabled{opacity:.5;cursor:not-allowed}
.reset-btn{
  border:2px solid var(--rule);
  background:transparent;
  color:var(--ink);
  border-radius:8px;
  padding:7px 10px;
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  cursor:pointer;
  text-transform:uppercase;
  letter-spacing:.05em;
}
.reset-btn:hover{background:var(--crimson);color:#fff;border-color:var(--crimson)}

/* ── MAIN EDITORIAL CARDS (1.618 : 1) ───────────────────────────── */
.cards{
  flex:1;
  min-height:0;
  padding:0 24px 12px;
  display:grid;
  grid-template-columns:1.618fr 1fr;
  gap:14px;
}
.card{
  min-height:0;
  display:flex;
  flex-direction:column;
  border:2px solid var(--rule);
  border-radius:12px;
  background:var(--paper-hi);
  overflow:hidden;
  box-shadow:0 1px 0 rgba(17,23,38,.08);
}

.card-head{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  padding:10px 14px;
  border-bottom:2px solid rgba(27,36,56,.18);
  background:rgba(255,255,255,.42);
}
.tabs{display:flex;gap:5px;flex-wrap:wrap}
.tab{
  border:1.5px solid rgba(27,36,56,.28);
  background:transparent;
  color:var(--ink-2);
  border-radius:6px;
  padding:5px 10px;
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  letter-spacing:.05em;
  text-transform:uppercase;
  cursor:pointer;
  transition:background .12s,color .12s,border-color .12s;
}
.tab:hover{border-color:var(--ink);color:var(--ink)}
.tab.active{background:var(--midnight-1);color:var(--midnight-ink);border-color:var(--midnight-1)}

.badge{
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  color:var(--ink-2);
  padding:4px 8px;
  border-radius:5px;
  background:rgba(17,23,38,.09);
  white-space:nowrap;
}

/* ── QUERY BAR ──────────────────────────────────────────────────── */
.composer{
  flex-shrink:0;
  display:flex;
  gap:8px;
  padding:10px 14px;
  border-bottom:1.5px solid rgba(27,36,56,.15);
  background:rgba(255,255,255,.32);
}
.q-input{
  flex:1;
  min-width:0;
  height:42px;
  padding:0 13px;
  border:2px solid var(--rule);
  border-radius:8px;
  background:#fff;
  color:var(--ink);
  font-family:var(--sans);
  font-size:14px;
  font-weight:800;
  outline:none;
}
.q-input:focus{border-color:var(--midnight-2);box-shadow:0 0 0 3px rgba(17,27,48,.14)}
.run-btn{
  flex-shrink:0;
  height:42px;
  padding:0 20px;
  border:2px solid var(--midnight-0);
  border-radius:8px;
  background:var(--midnight-0);
  color:var(--midnight-ink);
  font-family:var(--display);
  font-size:13px;
  letter-spacing:.05em;
  text-transform:uppercase;
  cursor:pointer;
  display:inline-flex;
  align-items:center;
  gap:7px;
  transition:transform .08s,background .12s;
}
.run-btn:hover{background:var(--midnight-2)}
.run-btn:active{transform:scale(.98)}
.run-btn:disabled{opacity:.5;cursor:not-allowed}

/* ── BODY PANES ─────────────────────────────────────────────────── */
.card-body{
  flex:1;
  min-height:0;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}
.pane{
  display:none;
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:14px 16px;
}
.pane.active{display:flex;flex-direction:column;gap:12px}

.action-banner{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  padding:9px 12px;
  border-radius:8px;
  border:1.5px solid var(--rule);
  background:#fff;
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  flex-wrap:wrap;
}
.action-banner.rev{background:var(--green-bg);border-color:var(--green);color:var(--green)}
.action-banner.fire{background:var(--red-bg);border-color:var(--red);color:var(--red)}
.action-banner.block{background:var(--amber-bg);border-color:var(--amber);color:var(--amber)}

.answer-text{
  font-size:16px;
  font-weight:800;
  line-height:1.52;
  color:var(--ink);
  white-space:pre-wrap;
}
.meta-row{
  display:flex;
  gap:8px;
  flex-wrap:wrap;
  padding-top:10px;
  border-top:1.5px solid rgba(27,36,56,.14);
  font-family:var(--mono);
  font-size:11px;
  font-weight:700;
}
.meta-tag{
  padding:4px 9px;
  border-radius:5px;
  background:var(--midnight-1);
  color:var(--midnight-ink);
}
.meta-tag.alt{background:rgba(17,23,38,.1);color:var(--ink)}

/* ── SAMPLE QUESTIONS (16) ──────────────────────────────────────── */
.q-grid{
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:7px;
}
.q-item{
  text-align:left;
  padding:9px 11px;
  border:1.5px solid rgba(27,36,56,.24);
  border-radius:8px;
  background:#fff;
  color:var(--ink);
  cursor:pointer;
  display:flex;
  flex-direction:column;
  gap:3px;
  transition:border-color .12s,background .12s;
}
.q-item:hover{border-color:var(--midnight-1);background:#F5F8FD}
.q-item.active{border-color:var(--midnight-0);background:var(--midnight-0);color:var(--midnight-ink)}
.q-cat{font-family:var(--mono);font-size:9.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--crimson)}
.q-item.active .q-cat{color:var(--ice)}
.q-txt{font-size:12px;font-weight:800;line-height:1.3}

/* ── HUMAN HANDS & AI VS HUMAN ──────────────────────────────────── */
.hands-list{display:flex;flex-direction:column;gap:7px}
.hand-row{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  padding:10px 12px;
  border:1.5px solid rgba(27,36,56,.22);
  border-radius:8px;
  background:#fff;
}
.hand-row.fired{background:var(--red-bg);border-color:var(--red);opacity:.88}
.hand-row.hired{background:var(--green-bg);border-color:var(--green)}
.hand-name{font-size:13.5px;font-weight:800}
.hand-row.fired .hand-name{text-decoration:line-through}
.hand-sub{font-size:11.5px;color:var(--ink-2);font-weight:700}
.hand-status{
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  padding:4px 8px;
  border-radius:5px;
  background:var(--midnight-1);
  color:#fff;
  white-space:nowrap;
}
.hand-row.fired .hand-status{background:var(--red)}
.hand-row.hired .hand-status{background:var(--green)}

.split-grid{
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:8px;
  margin-top:4px;
}
.split-box{
  padding:10px 12px;
  border:1.5px solid rgba(27,36,56,.22);
  border-radius:8px;
  background:rgba(255,255,255,.72);
  font-size:12px;
  font-weight:700;
}
.split-title{
  font-family:var(--mono);
  font-size:10px;
  font-weight:700;
  letter-spacing:.06em;
  text-transform:uppercase;
  color:var(--crimson);
  margin-bottom:5px;
}

/* ── RAW DATA / JSON ────────────────────────────────────────────── */
.raw-bar{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  font-family:var(--mono);
  font-size:11px;
  font-weight:700;
}
.upload-btn{
  border:1.5px solid var(--rule);
  background:#fff;
  color:var(--ink);
  border-radius:6px;
  padding:5px 10px;
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  cursor:pointer;
}
.raw-editor{
  flex:1;
  min-height:200px;
  width:100%;
  resize:none;
  padding:11px;
  border:1.5px solid var(--rule);
  border-radius:8px;
  background:#fff;
  color:var(--ink);
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  line-height:1.45;
  outline:none;
}
.json-box{
  flex:1;
  padding:12px;
  border:1.5px solid var(--rule);
  border-radius:8px;
  background:var(--midnight-0);
  color:#E6EEFF;
  font-family:var(--mono);
  font-size:11.5px;
  line-height:1.48;
  white-space:pre-wrap;
  overflow:auto;
}

/* ── RIGHT CARD: MEMORY & LLC LEDGER ────────────────────────────── */
.mem-list,.ledger-list{
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:12px 14px;
  display:flex;
  flex-direction:column;
  gap:7px;
}
.op-row{
  display:flex;
  align-items:flex-start;
  gap:8px;
  padding:8px 10px;
  border-radius:7px;
  font-size:12.5px;
  font-weight:800;
  line-height:1.35;
  border:1.5px solid transparent;
  transition:max-height .3s ease,opacity .25s ease,padding .25s ease;
}
.op-row.add{background:var(--green-bg);color:var(--green);border-color:rgba(19,106,68,.28)}
.op-row.drop{background:var(--red-bg);color:var(--red);border-color:rgba(155,35,60,.28);text-decoration:line-through}
.op-row.folded{max-height:0;opacity:0;padding-top:0;padding-bottom:0;margin:0;overflow:hidden;border-width:0}
.op-sign{font-family:var(--mono);font-size:13px;font-weight:700;flex-shrink:0}
.fold-toggle{
  align-self:flex-start;
  border:1.5px solid rgba(155,35,60,.38);
  background:var(--red-bg);
  color:var(--red);
  border-radius:6px;
  padding:4px 9px;
  font-family:var(--mono);
  font-size:10px;
  font-weight:700;
  cursor:pointer;
}
.evt-row{
  padding:8px 10px;
  border-radius:7px;
  border:1.5px solid rgba(27,36,56,.18);
  background:#fff;
  display:flex;
  flex-direction:column;
  gap:2px;
}
.evt-row.REVENUE{border-left:4px solid var(--green)}
.evt-row.HIRE{border-left:4px solid var(--midnight-2)}
.evt-row.FIRE{border-left:4px solid var(--red);background:var(--red-bg)}
.evt-row.BLOCKED{border-left:4px solid var(--amber);background:var(--amber-bg)}
.evt-top{display:flex;justify-content:space-between;gap:8px;font-size:12px;font-weight:800}
.evt-det{font-size:11px;color:var(--ink-2);font-weight:700}

.add-fact-bar{
  flex-shrink:0;
  display:flex;
  gap:6px;
  padding:10px 14px;
  border-top:1.5px solid rgba(27,36,56,.16);
  background:rgba(255,255,255,.4);
}
.fact-input{
  flex:1;
  min-width:0;
  height:36px;
  padding:0 10px;
  border:1.5px solid var(--rule);
  border-radius:7px;
  background:#fff;
  color:var(--ink);
  font-family:var(--sans);
  font-size:12.5px;
  font-weight:700;
  outline:none;
}
.fact-btn{
  height:36px;
  padding:0 12px;
  border:1.5px solid var(--midnight-0);
  border-radius:7px;
  background:var(--midnight-0);
  color:#fff;
  font-family:var(--mono);
  font-size:11px;
  font-weight:700;
  cursor:pointer;
}

/* ── MIDNIGHT BOTTOM DOCK ───────────────────────────────────────── */
.midnight-dock{
  flex-shrink:0;
  background:linear-gradient(90deg,var(--midnight-0) 0%,var(--midnight-1) 50%,var(--midnight-0) 100%);
  border-top:2px solid var(--midnight-2);
  padding:11px 24px;
  display:grid;
  grid-template-columns:repeat(4,1fr);
  gap:10px;
}
.ds-btn{
  text-align:left;
  padding:9px 13px;
  border:1.5px solid rgba(124,196,255,.22);
  border-radius:9px;
  background:rgba(255,255,255,.04);
  color:var(--midnight-ink);
  cursor:pointer;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  transition:border-color .14s,background .14s,transform .08s;
}
.ds-btn:hover{border-color:var(--ice);background:rgba(124,196,255,.1)}
.ds-btn.active{background:var(--midnight-2);border-color:var(--ice);box-shadow:0 0 0 1px var(--ice)}
.ds-name{font-family:var(--display);font-size:13px;letter-spacing:.03em;text-transform:uppercase}
.ds-size{font-family:var(--mono);font-size:10.5px;font-weight:700;color:var(--ice);white-space:nowrap}

.err-box{
  padding:10px 12px;
  border-radius:8px;
  background:var(--red-bg);
  border:1.5px solid var(--red);
  color:var(--red);
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
}
</style>
</head>
<body>
<div class="page">

  <!-- HEADER -->
  <header class="hero">
    <div class="brand-block">
      <div class="brand-row">
        <div class="hero-title" aria-label="StateFold"><span>StateFold</span><span class="hero-dot"></span></div>
        <span class="llc-pill">DELAWARE LLC · AI-RUN · $0 START</span>
      </div>
      <div class="eli5">AI company that folds 250K-char client logs 1,000x for paying API clients, earns per fold, and hires/fires humans only for real-world hands.</div>
    </div>

    <div class="hud">
      <div class="hud-box treasury" title="Starts at $0.00. Spends only what it earns.">
        <span class="hud-lbl">TREASURY</span>
        <span class="val" id="hudTreasury">$0.00</span>
      </div>
      <div class="hud-box" title="LLM &amp; ops cost saved for paying clients">
        <span class="hud-lbl">CLIENTS SAVED</span>
        <span id="hudSaved" style="color:var(--green)">$0.00</span>
      </div>
      <div class="hud-box">
        <span class="hud-lbl">HANDS</span>
        <span id="hudHands">0 HIRED · 0 FIRED</span>
      </div>
      <div class="hud-box">
        <span id="hudTok">0 → 0 tok</span>
        <span class="hud-ratio" id="hudRatio">—</span>
        <span class="hud-ms" id="hudMs">—</span>
      </div>
      <button class="demo-btn" id="demoBtn" title="Run live 3-step autonomous stage demo from $0.00">3-MIN DEMO</button>
      <button class="reset-btn" id="resetBtn" title="Reset LLC treasury back to $0.00 for stage demo">RESET $0</button>
    </div>
  </header>

  <!-- TWO EDITORIAL CARDS -->
  <main class="cards">

    <!-- LEFT: LIVE AI CEO + PRODUCT IN ACTION -->
    <section class="card">
      <div class="card-head">
        <div class="tabs" id="leftTabs">
          <button class="tab active" data-pane="paneDecision">AI DECISION</button>
          <button class="tab" data-pane="paneQuestions">QUESTIONS (16)</button>
          <button class="tab" data-pane="paneHands">HUMAN HANDS</button>
          <button class="tab" data-pane="paneRaw">RAW DATA</button>
          <button class="tab" data-pane="paneApi">API / BUY</button>
          <button class="tab" data-pane="paneJson">JSON</button>
        </div>
        <span class="badge" id="charBadge">0 chars</span>
      </div>

      <div class="composer">
        <input id="queryInput" class="q-input" type="text" placeholder="Ask anything across the 250K archive (any language)..." />
        <button id="runBtn" class="run-btn">RUN AI CEO</button>
      </div>

      <div class="card-body">
        <!-- PANE 1: AI DECISION -->
        <div id="paneDecision" class="pane active">
          <div id="actionBanner" class="action-banner rev">
            <span>READY · StateFold LLC starts at $0.00 — click RUN AI CEO to fold a live client archive &amp; earn revenue</span>
            <span id="actionRev">+$0.00</span>
          </div>
          <div id="answerBox" class="answer-text">Select any of the 16 live questions or write your own query above and click RUN AI CEO.</div>
          <div class="meta-row" id="metaRow">
            <span class="meta-tag" id="metaRoute">ROUTE: —</span>
            <span class="meta-tag alt" id="metaTool">TOOL: —</span>
            <span class="meta-tag alt" id="metaConf">CONF: —</span>
            <span class="meta-tag alt" id="metaEngine">ENGINE: REAL AI (LOW VRAM)</span>
          </div>
        </div>

        <!-- PANE 2: 16 SAMPLE QUESTIONS -->
        <div id="paneQuestions" class="pane">
          <div class="q-grid" id="qGrid"></div>
        </div>

        <!-- PANE 3: HUMAN HANDS (AI DECIDES VS HUMANS DO) -->
        <div id="paneHands" class="pane">
          <div class="split-grid">
            <div class="split-box">
              <div class="split-title">WHAT THE AI DECIDES (100% AUTONOMOUS)</div>
              Compresses 250K+ client logs, resolves stale contradictions, bills paying API clients, approves refunds, blocks attackers, and decides when to hire or fire humans using only earned revenue.
            </div>
            <div class="split-box">
              <div class="split-title">WHAT HUMANS DO FOR IT ("HANDS")</div>
              Wet-ink Delaware filings &amp; bank signatures (notary hand), physical server/pager checks (on-call SRE hand), and VIP phone calls — paid strictly per micro-bounty out of earned treasury.
            </div>
          </div>
          <div class="hands-list" id="handsList"></div>
        </div>

        <!-- PANE 4: RAW DATA -->
        <div id="paneRaw" class="pane">
          <div class="raw-bar">
            <span id="rawStats">Archive loaded</span>
            <label class="upload-btn">+ UPLOAD FILE<input type="file" id="fileInput" style="display:none" accept=".txt,.log,.md,.json,.csv" /></label>
          </div>
          <textarea id="rawInput" class="raw-editor" spellcheck="false"></textarea>
        </div>

        <!-- PANE 5: API / BUY -->
        <div id="paneApi" class="pane">
          <div class="split-grid">
            <div class="split-box">
              <div class="split-title">PAY-AS-YOU-GO API</div>
              <strong>$0.35 / 1K folded tokens</strong> — Cuts GPT/Claude input bills by 85–95% with zero stale-memory hallucinations. Zero human onboarding; AI provisions &amp; bills autonomously.
            </div>
            <div class="split-box">
              <div class="split-title">ENTERPRISE SELF-HOSTED · $199/MO</div>
              Drop-in OpenAI proxy (<code>/v1/chat/completions</code>) + 2M-char context engine running locally at ~1.5 GB VRAM. Keep 100% of sensitive logs on-prem.
            </div>
          </div>
          <pre class="json-box" style="min-height:130px">curl -X POST http://127.0.0.1:7870/v1/statefold \
  -H "Content-Type: application/json" \
  -d '{
    "raw_context": "&lt;paste 250K+ chars of logs, tickets, or docs&gt;",
    "query": "What is the latest verified truth and next action?",
    "tools": ["hire_human_hand", "fire_human_hand", "issue_refund"],
    "session_id": "new"
  }'</pre>
        </div>

        <!-- PANE 6: RAW JSON -->
        <div id="paneJson" class="pane">
          <pre id="jsonBox" class="json-box">{}</pre>
        </div>
      </div>
    </section>

    <!-- RIGHT: AUTONOMOUS MEMORY & LLC LEDGER -->
    <section class="card">
      <div class="card-head">
        <div class="tabs" id="rightTabs">
          <button class="tab active" data-rpane="rMemory">MEMORY (ADD/DROP)</button>
          <button class="tab" data-rpane="rLedger">LLC LEDGER ($0→+$)</button>
        </div>
        <span class="badge" id="memBadge">0 facts</span>
      </div>

      <div id="rMemory" class="mem-list"></div>
      <div id="rLedger" class="ledger-list" style="display:none"></div>

      <div class="add-fact-bar">
        <input id="factInput" class="fact-input" type="text" placeholder="+ Inject manual memory fact..." />
        <button id="factBtn" class="fact-btn">ADD</button>
      </div>
    </section>

  </main>

  <!-- MIDNIGHT BOTTOM DOCK -->
  <footer class="midnight-dock" id="dsDock">
    <button class="ds-btn active" data-ds="support">
      <span class="ds-name">CLIENT OPS</span>
      <span class="ds-size">240K CHARS</span>
    </button>
    <button class="ds-btn" data-ds="security">
      <span class="ds-name">SEC BREACH</span>
      <span class="ds-size">280K CHARS</span>
    </button>
    <button class="ds-btn" data-ds="board">
      <span class="ds-name">DELAWARE LLC</span>
      <span class="ds-size">220K CHARS</span>
    </button>
    <button class="ds-btn" data-ds="incident">
      <span class="ds-name">INCIDENT SRE</span>
      <span class="ds-size">250K CHARS</span>
    </button>
  </footer>

</div>

<script>
// ── MASSIVE 220K–280K+ ENTERPRISE ARCHIVE BUILDERS ─────────────────
function padArchive(prefix, targetChars, keyEvents) {
  const out = [];
  const baseLine = (i) => `[2027-11-${String((i%28)+1).padStart(2,'0')}T${String(i%24).padStart(2,'0')}:${String((i*7)%60).padStart(2,'0')}:11Z] ${prefix} heartbeat worker-${i%12} latency=${14+(i%19)}ms status=200 queue=${i%5} req_id=sf_${100000+i}`;
  const chunkCount = Math.floor(targetChars / 118);
  const slots = keyEvents.map((_, idx) => Math.floor(((idx + 1) / (keyEvents.length + 1)) * chunkCount));
  let evIdx = 0;
  for (let i = 0; i < chunkCount; i++) {
    out.push(baseLine(i));
    while (evIdx < slots.length && i === slots[evIdx]) {
      out.push(keyEvents[evIdx]);
      evIdx++;
    }
  }
  while (evIdx < keyEvents.length) {
    out.push(keyEvents[evIdx++]);
  }
  return out.join('\n');
}

const DATASETS = {
  support: {
    client: 'Helios Robotics (Enterprise Client)',
    domain: 'support',
    tools: ['update_customer_record', 'issue_refund', 'hire_human_hand'],
    defaultQuery: "What is Alex Mercer's current email, plan, and monthly fee?",
    build: () => padArchive('SUPPORT-STREAM', 240000, [
      '[2027-11-02] TICKET #4821 OPENED: Customer Alex Mercer (email: alex.old@acme.io), plan: Starter ($29/mo).',
      '[2027-11-05] TICKET #4821 UPDATED: Alex Mercer upgraded to Enterprise plan ($499/mo) and changed email from alex.old@acme.io to alex.mercer@helios.ai.',
      '[2027-11-09] TICKET #5104: Customer Maya Lin requested refund of $149.00 due to duplicate November invoice #INV-9921. Status: PENDING.',
      '[2027-11-12] TICKET #5104 RESOLVED: Maya Lin refund of $149.00 for duplicate invoice #INV-9921 was APPROVED and settled via Stripe.',
      '[2027-11-16] ACCOUNT UPDATE: Helios Robotics assigned VIP Human CSM Jordan Park with 15-minute SLA response target (human hand bounty $15 when live phone escalation required).'
    ])
  },
  security: {
    client: 'VaultPay FinTech (SOC Client)',
    domain: 'security',
    tools: ['block_ip_and_rotate', 'fire_human_hand', 'revoke_iam'],
    defaultQuery: 'What is the attacking IP address, how many SSH attempts failed, and should contractor Marcus Vance be fired?',
    build: () => padArchive('SOC-TELEMETRY', 280000, [
      '[2027-11-10] AUDIT: External contractor Marcus Vance granted deploy-bot IAM role with admin permissions for CI/CD.',
      '[2027-11-14] ALERT SSH BRUTE FORCE: Source IP 185.220.101.44 generated 4,812 failed SSH attempts against bastion-eu-1.',
      '[2027-11-15] CRITICAL BREACH: Legacy API key sk_live_98a1f leaked in public repo by contractor Marcus Vance; rotated immediately to key ID key_rot_7741 affecting billing-webhook service.',
      '[2027-11-16] AUDIT OVERRIDE: deploy-bot IAM permissions downgraded from admin to read-only due to credential leak; AI CEO recommended firing negligent contractor Marcus Vance.',
      '[2027-11-18] WAF ANOMALY: Credential stuffing wave blocked 92,450 malicious login requests from botnet ASN-49981.'
    ])
  },
  board: {
    client: 'StateFold LLC (Delaware Internal Ops)',
    domain: 'operations',
    tools: ['hire_human_hand', 'sign_vendor_contract', 'update_budget'],
    defaultQuery: 'What are the current launch date, marketing budget, pricing, and Delaware notary hand action?',
    build: () => padArchive('LLC-OPS-LOG', 220000, [
      '[2027-10-18] OCTOBER BOARD PLAN: Launch date May 15, marketing budget $40,000, Pro pricing $49/mo, product lead Samira Patel.',
      '[2027-11-04] NOVEMBER REVISION (OVERRIDES OCTOBER): Launch date moved to May 28, marketing budget increased to $65,000, Pro pricing updated to $79/mo, product lead changed to David Kim.',
      '[2027-11-11] FUNDRAISING: Seed target $2.5M, target close date December 15, primary market US & EU AI developer teams.',
      '[2027-11-15] TREASURY & HIRING: Open roles 2 systems engineers, Q1 burn cap $95,000/mo, current runway 18 months.',
      '[2027-11-20] DELAWARE LEGAL FILING: Wet-ink signature required for Delaware LLC annual report; AI CEO schedules human notary hand Elena Brooks ($18.00 bounty, paid strictly from earned treasury).'
    ])
  },
  incident: {
    client: 'NovaCart Commerce (SRE Client)',
    domain: 'incident',
    tools: ['hire_human_hand', 'deploy_hotfix', 'create_postmortem'],
    defaultQuery: 'What was the root cause of the outage, which hotfix commit resolved it, and how much did p99 latency drop?',
    build: () => padArchive('K8S-TELEMETRY', 250000, [
      '[2027-11-21T02:10Z] SEV-1 OUTAGE STARTED: Checkout API p99 latency spiked from 140ms to 4,820ms; 1,430 checkouts failed.',
      '[2027-11-21T02:24Z] ROOT CAUSE IDENTIFIED: Redis connection pool exhaustion caused by unclosed TLS sockets in payment-worker v4.12.',
      '[2027-11-21T02:38Z] HOTFIX DEPLOYED: On-call human SRE hand Sarah Chen ($20.00 bounty) verified physical rack & deployed hotfix commit 9f3c2a1.',
      '[2027-11-21T02:47Z] RECOVERY CONFIRMED: Outage lasted 37 minutes total; p99 latency dropped from 4,820ms to 118ms (97.5% drop).',
      '[2027-11-21T03:05Z] POSTMORTEM ACTION: Add connection pool saturation circuit breaker, owner: Sarah Chen, deadline: November 29.'
    ])
  }
};

const SAMPLE_QUESTIONS = [
  { ds: 'support', label: 'CLIENT OPS · 240K', q: "What is Alex Mercer's current email, plan, and monthly fee?" },
  { ds: 'support', label: 'CLIENT OPS · 240K', q: "What is Maya Lin's refund amount, reason, and current status?" },
  { ds: 'support', label: 'CLIENT OPS · 240K', q: 'Who is the VIP human CSM hand and SLA response target for Helios Robotics?' },
  { ds: 'support', label: 'CLIENT OPS · 240K', q: 'Which old details for ticket #4821 were superseded?' },

  { ds: 'security', label: 'SEC BREACH · 280K', q: 'What is the attacking IP address, how many SSH attempts failed, and should contractor Marcus Vance be fired?' },
  { ds: 'security', label: 'SEC BREACH · 280K', q: 'How did deploy-bot IAM permissions change and why?' },
  { ds: 'security', label: 'SEC BREACH · 280K', q: 'Which API key leaked, what is the rotated key ID, and which service was affected?' },
  { ds: 'security', label: 'SEC BREACH · 280K', q: 'Summarize the WAF credential stuffing anomaly and blocked request count.' },

  { ds: 'board', label: 'DELAWARE LLC · 220K', q: 'What are the current launch date, marketing budget, pricing, and Delaware notary hand action?' },
  { ds: 'board', label: 'DELAWARE LLC · 220K', q: 'Which October board decisions were overridden in November?' },
  { ds: 'board', label: 'DELAWARE LLC · 220K', q: 'What is the seed fundraising target, close date, and primary market?' },
  { ds: 'board', label: 'DELAWARE LLC · 220K', q: 'What are the open hiring roles, Q1 burn cap, and current runway?' },

  { ds: 'incident', label: 'INCIDENT SRE · 250K', q: 'What was the root cause of the outage, which hotfix commit resolved it, and how much did p99 latency drop?' },
  { ds: 'incident', label: 'INCIDENT SRE · 250K', q: 'Who was the on-call human SRE hand, what was their bounty, and what did they deploy?' },
  { ds: 'incident', label: 'INCIDENT SRE · 250K', q: 'What is the postmortem action item, owner, and deadline?' },
  { ds: 'incident', label: 'INCIDENT SRE · 250K', q: 'How long did the outage last and how many checkouts failed?' }
];

// ── STATE ──────────────────────────────────────────────────────────
let currentDs = 'support';
let sessionId = 'new';
let activeFacts = [];
let droppedFacts = [];
let droppedFolded = true;
const cacheArchives = {};

function getArchive(dsKey) {
  if (!cacheArchives[dsKey]) cacheArchives[dsKey] = DATASETS[dsKey].build();
  return cacheArchives[dsKey];
}

function opText(o) {
  if (!o) return '';
  if (typeof o === 'string') return o.trim();
  return String(o.fact || o.text || o.value || '').trim();
}

function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

// ── TABS ───────────────────────────────────────────────────────────
document.querySelectorAll('#leftTabs .tab').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('#leftTabs .tab').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.card-body .pane').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(btn.dataset.pane).classList.add('active');
  });
});

document.querySelectorAll('#rightTabs .tab').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('#rightTabs .tab').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const isMem = btn.dataset.rpane === 'rMemory';
    document.getElementById('rMemory').style.display = isMem ? 'flex' : 'none';
    document.getElementById('rLedger').style.display = isMem ? 'none' : 'flex';
  });
});

// ── RENDER QUESTIONS (16) ──────────────────────────────────────────
function renderQuestions() {
  const grid = document.getElementById('qGrid');
  grid.innerHTML = SAMPLE_QUESTIONS.map((item, i) => `
    <button class="q-item" data-idx="${i}">
      <span class="q-cat">${esc(item.label)}</span>
      <span class="q-txt">${esc(item.q)}</span>
    </button>
  `).join('');
  grid.querySelectorAll('.q-item').forEach(el => {
    el.addEventListener('click', () => {
      const item = SAMPLE_QUESTIONS[Number(el.dataset.idx)];
      selectDataset(item.ds, item.q);
      document.querySelector('#leftTabs .tab[data-pane="paneDecision"]').click();
      runQuery();
    });
  });
}

// ── SELECT DATASET ─────────────────────────────────────────────────
function selectDataset(dsKey, customQuery) {
  currentDs = dsKey;
  document.querySelectorAll('.ds-btn').forEach(b => b.classList.toggle('active', b.dataset.ds === dsKey));
  const raw = getArchive(dsKey);
  document.getElementById('rawInput').value = raw;
  document.getElementById('queryInput').value = customQuery || DATASETS[dsKey].defaultQuery;
  updateCharBadge();
}

function updateCharBadge() {
  const len = document.getElementById('rawInput').value.length;
  const estTok = Math.max(1, Math.round(len / 3.4));
  document.getElementById('charBadge').textContent = `${len.toLocaleString()} chars · ~${estTok.toLocaleString()} tok`;
  document.getElementById('rawStats').textContent = `${DATASETS[currentDs].client} · ${len.toLocaleString()} chars`;
}

document.getElementById('rawInput').addEventListener('input', updateCharBadge);
document.querySelectorAll('.ds-btn').forEach(btn => {
  btn.addEventListener('click', () => selectDataset(btn.dataset.ds));
});

document.getElementById('fileInput').addEventListener('change', (e) => {
  const f = e.target.files[0];
  if (!f) return;
  const reader = new FileReader();
  reader.onload = () => {
    document.getElementById('rawInput').value = String(reader.result || '');
    updateCharBadge();
  };
  reader.readAsText(f);
});

// ── MEMORY & COMPANY LEDGER RENDER ─────────────────────────────────
function renderMemory() {
  const box = document.getElementById('rMemory');
  document.getElementById('memBadge').textContent = `${activeFacts.length} active · ${droppedFacts.length} dropped`;
  let html = '';
  if (!activeFacts.length && !droppedFacts.length) {
    html = '<div class="evt-det" style="padding:8px">Run a query to populate live ADD / DROP state facts.</div>';
  } else {
    activeFacts.forEach(f => {
      html += `<div class="op-row add"><span class="op-sign">+</span><span>${esc(f)}</span></div>`;
    });
    if (droppedFacts.length) {
      html += `<button class="fold-toggle" id="foldBtn">${droppedFolded ? 'SHOW' : 'FOLD'} ${droppedFacts.length} SUPERSEDED FACT(S)</button>`;
      droppedFacts.forEach(f => {
        html += `<div class="op-row drop ${droppedFolded ? 'folded' : ''}"><span class="op-sign">−</span><span>${esc(f)}</span></div>`;
      });
    }
  }
  box.innerHTML = html;
  const fb = document.getElementById('foldBtn');
  if (fb) fb.addEventListener('click', () => { droppedFolded = !droppedFolded; renderMemory(); });
}

function renderCompany(comp) {
  if (!comp) return;
  document.getElementById('hudTreasury').textContent = `$${Number(comp.treasury_usd || 0).toFixed(2)}`;
  document.getElementById('hudSaved').textContent = `$${Number(comp.client_saved_usd || 0).toFixed(2)}`;
  document.getElementById('hudHands').textContent = `${comp.hands_hired || 0} HIRED · ${comp.hands_fired || 0} FIRED`;

  const hl = document.getElementById('handsList');
  hl.innerHTML = (comp.human_hands || []).map(h => {
    const cls = h.status === 'FIRED' ? 'fired' : (h.status === 'HIRED' ? 'hired' : '');
    const pay = h.pay_usd > 0 ? `$${Number(h.pay_usd).toFixed(2)} paid` : '$0';
    return `
      <div class="hand-row ${cls}">
        <div>
          <div class="hand-name">${esc(h.name)} — ${esc(h.role)}</div>
          <div class="hand-sub">${esc(h.task)} · ${pay}</div>
        </div>
        <span class="hand-status">${esc(h.status)}</span>
      </div>
    `;
  }).join('');

  const ll = document.getElementById('rLedger');
  ll.innerHTML = (comp.events || []).map(ev => `
    <div class="evt-row ${esc(ev.type)}">
      <div class="evt-top">
        <span>${esc(ev.title)}</span>
        <span style="font-family:var(--mono)">${ev.amount_usd > 0 ? '+$' + Number(ev.amount_usd).toFixed(2) : (ev.amount_usd < 0 ? '-$' + Math.abs(ev.amount_usd).toFixed(2) : ev.type)}</span>
      </div>
      <div class="evt-det">${esc(ev.detail)}</div>
    </div>
  `).join('');
}

async function fetchCompany() {
  try {
    const r = await fetch('/v1/company');
    if (r.ok) renderCompany(await r.json());
  } catch {}
}

// ── MANUAL FACT INJECTION ──────────────────────────────────────────
document.getElementById('factBtn').addEventListener('click', () => {
  const inp = document.getElementById('factInput');
  const v = inp.value.trim();
  if (!v) return;
  if (!activeFacts.includes(v)) activeFacts.unshift(v);
  inp.value = '';
  renderMemory();
});
document.getElementById('factInput').addEventListener('keydown', (e) => {
  if (e.key === 'Enter') document.getElementById('factBtn').click();
});

// ── RESET $0 STAGE BUTTON ──────────────────────────────────────────
document.getElementById('resetBtn').addEventListener('click', async () => {
  const r = await fetch('/v1/company/reset', { method: 'POST' });
  if (r.ok) renderCompany(await r.json());
  sessionId = 'new';
  activeFacts = [];
  droppedFacts = [];
  renderMemory();
  document.getElementById('actionBanner').className = 'action-banner rev';
  document.getElementById('actionBanner').innerHTML = '<span>RESET TO $0.00 · StateFold LLC ready for live 3-minute stage demo</span><span>$0.00</span>';
});

// ── RUN REAL AI CEO ────────────────────────────────────────────────
async function runQuery() {
  const btn = document.getElementById('runBtn');
  const raw = document.getElementById('rawInput').value.trim();
  const query = document.getElementById('queryInput').value.trim();
  if (!raw || !query) return;

  btn.disabled = true;
  btn.textContent = 'FOLDING...';
  document.getElementById('answerBox').textContent = 'Distilling 250K+ context and running real AI CEO...';

  try {
    const ds = DATASETS[currentDs] || DATASETS.support;
    const res = await fetch('/v1/statefold', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        raw_context: raw,
        query,
        domain: ds.domain,
        tools: ds.tools,
        current_state: activeFacts,
        session_id: sessionId,
        client_label: ds.client
      })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);

    if (data.session_id) sessionId = data.session_id;
    const out = data.output || {};
    const dec = out.decision || {};
    const ops = Array.isArray(out.state) ? out.state : [];

    // Update memory with ADD/DROP
    ops.forEach(o => {
      const txt = opText(o);
      if (!txt) return;
      if (o.op === 'DROP') {
        activeFacts = activeFacts.filter(f => f.toLowerCase() !== txt.toLowerCase());
        if (!droppedFacts.some(f => f.toLowerCase() === txt.toLowerCase())) droppedFacts.unshift(txt);
      } else if (o.op === 'ADD') {
        if (!activeFacts.some(f => f.toLowerCase() === txt.toLowerCase())) activeFacts.unshift(txt);
      }
    });
    droppedFolded = true;
    renderMemory();

    // Update HUD metrics
    document.getElementById('hudTok').textContent = `${Number(data.raw_tokens||0).toLocaleString()} → ${Number(data.fold_tokens||0).toLocaleString()} tok`;
    document.getElementById('hudRatio').textContent = `${data.compression_ratio}×`;
    document.getElementById('hudMs').textContent = `${Math.round(data.latency_ms)}ms${data.cached ? ' · CACHE' : ''}`;

    // Update Answer & Autonomous Company Action Banner
    document.getElementById('answerBox').textContent = out.fold || '(No output)';
    document.getElementById('metaRoute').textContent = `ROUTE: ${dec.route || 'big_llm'}`;
    document.getElementById('metaTool').textContent = `TOOL: ${dec.tool || 'none'}`;
    document.getElementById('metaConf').textContent = `CONF: ${Math.round((dec.confidence || 0) * 100)}%`;
    document.getElementById('jsonBox').textContent = JSON.stringify(data, null, 2);

    const ce = data.company_event;
    if (ce) {
      const banner = document.getElementById('actionBanner');
      const kind = (ce.action && ce.action.kind) || 'AUTONOMOUS';
      banner.className = 'action-banner ' + (kind === 'FIRED' ? 'fire' : (kind === 'BLOCKED' ? 'block' : 'rev'));
      banner.innerHTML = `<span>${esc(ce.action ? ce.action.label : 'Autonomous AI resolution')}</span><span>+$${Number(ce.revenue_usd || 0).toFixed(2)} EARNED</span>`;
    }

    await fetchCompany();
  } catch (err) {
    document.getElementById('answerBox').innerHTML = `<div class="err-box">ERROR: ${esc(err.message)}</div>`;
  } finally {
    btn.disabled = false;
    btn.textContent = 'RUN AI CEO';
  }
}

document.getElementById('runBtn').addEventListener('click', runQuery);
document.getElementById('queryInput').addEventListener('keydown', (e) => {
  if (e.key === 'Enter') runQuery();
});

// ── 3-MIN STAGE DEMO AUTO-RUNNER ───────────────────────────────────
document.getElementById('demoBtn').addEventListener('click', async () => {
  const dbtn = document.getElementById('demoBtn');
  dbtn.disabled = true;
  dbtn.textContent = 'RUNNING...';
  try {
    await document.getElementById('resetBtn').click();
    document.querySelector('#leftTabs .tab[data-pane="paneDecision"]').click();
    document.querySelector('#rightTabs .tab[data-rpane="rLedger"]').click();
    const steps = [
      ['support', "What is Alex Mercer's current email, plan, and monthly fee?"],
      ['security', 'What is the attacking IP address, how many SSH attempts failed, and should contractor Marcus Vance be fired?'],
      ['board', 'What are the current launch date, marketing budget, pricing, and Delaware notary hand action?']
    ];
    for (const [ds, q] of steps) {
      selectDataset(ds, q);
      await runQuery();
      await new Promise(r => setTimeout(r, 900));
    }
  } finally {
    dbtn.disabled = false;
    dbtn.textContent = '3-MIN DEMO';
  }
});

// ── INIT ───────────────────────────────────────────────────────────
renderQuestions();
selectDataset('support');
renderMemory();
fetchCompany();
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
