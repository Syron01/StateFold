"""StateFold UI — Space Gray Full-Viewport Golden-Ratio Monolith."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StateFold</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='16' fill='%231C1D21'/%3E%3Cpath d='M9 11h14M9 16h10M9 21h6' stroke='%23F2F3F5' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0;border:none;outline:none}

/* Space Gray — 90 / 60 / 10 anodized graphite tonal layers (zero lines) */
:root{
  /* 90% Deep Space Gray base */
  --l0:#111214;
  --l0-glow:#18191D;

  /* 60% Anodized graphite architectural layers */
  --l1:#191A1E;
  --l2:#222429;
  --l3:#2C2E35;
  --l4:#383B44;

  /* 10% Crisp machined silver & titanium white focal accent */
  --accent:#F3F4F6;
  --accent-ink:#111214;
  --ice:#C4C8D1;

  /* Typography */
  --ink:#F1F2F4;
  --ink-2:#A4A8B2;
  --ink-3:#6F737E;

  /* Semantic diff tones only */
  --add-bg:rgba(52,211,153,0.13);
  --add-ink:#6EE7B7;
  --drop-bg:rgba(251,113,133,0.13);
  --drop-ink:#FDA4AF;

  /* Golden Ratio (1.618) modular radii */
  --r-xl:32px;
  --r-lg:24px;
  --r-md:18px;
  --pill:999px;

  --sans:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --mono:'JetBrains Mono',ui-monospace,monospace;
}

html,body{
  height:100%;
  width:100%;
  overflow:hidden;
  background:
    radial-gradient(1200px 680px at 18% -12%, rgba(255,255,255,0.055), transparent 62%),
    radial-gradient(900px 600px at 88% 110%, rgba(180,186,198,0.05), transparent 60%),
    linear-gradient(168deg, var(--l0-glow) 0%, var(--l0) 60%, #0D0E10 100%);
  color:var(--ink);
  font-family:var(--sans);
  font-size:15px;
  line-height:1.5;
  -webkit-font-smoothing:antialiased;
}

/* Full-PC-Screen Stage (100vw x 100vh) */
.shell{
  width:100%;
  height:100vh;
  padding:14px 20px 18px;
  display:flex;
  flex-direction:column;
  gap:12px;
  overflow:hidden;
}

/* Minimal Header */
.top{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:14px;
  padding:0 6px;
}
.brand{
  display:flex;
  align-items:center;
  gap:10px;
  font-size:19px;
  font-weight:700;
  letter-spacing:-0.025em;
}
.brand-dot{
  width:34px;
  height:34px;
  border-radius:var(--pill);
  background:var(--l2);
  display:grid;
  place-items:center;
  color:var(--accent);
}
.top-meta{
  display:flex;
  align-items:center;
  gap:10px;
}
.status-pill{
  height:38px;
  padding:0 16px;
  border-radius:var(--pill);
  background:var(--l1);
  color:var(--ink-2);
  font-family:var(--mono);
  font-size:12.5px;
  display:inline-flex;
  align-items:center;
  gap:8px;
}
.dot-live{
  width:8px;
  height:8px;
  border-radius:var(--pill);
  background:var(--ice);
}

/* Tall Full-Round Buttons */
.btn{
  height:42px;
  padding:0 20px;
  border-radius:var(--pill);
  background:var(--l2);
  color:var(--ink);
  font-family:var(--sans);
  font-size:14px;
  font-weight:600;
  cursor:pointer;
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:8px;
  transition:background .16s ease, transform .14s ease;
  white-space:nowrap;
}
.btn:hover{background:var(--l3)}
.btn:active{transform:scale(0.98)}
.btn:disabled{opacity:.45;cursor:not-allowed;transform:none}

.btn-hero{
  height:50px;
  padding:0 30px;
  border-radius:var(--pill);
  background:var(--accent);
  color:var(--accent-ink);
  font-size:15.5px;
  font-weight:700;
  letter-spacing:-0.01em;
}
.btn-hero:hover:not(:disabled){background:#FFFFFF}

.btn-soft{
  height:38px;
  padding:0 16px;
  font-size:13px;
  background:var(--l2);
  color:var(--ink-2);
}
.btn-soft:hover{background:var(--l3);color:var(--ink)}
.btn-soft.active{background:var(--l4);color:var(--ink)}

/* ONE Unified Full-Viewport Monolith */
.monolith{
  flex:1;
  min-height:0;
  background:var(--l1);
  border-radius:var(--r-xl);
  padding:18px 20px;
  display:flex;
  flex-direction:column;
  gap:14px;
  box-shadow:0 28px 70px rgba(0,0,0,0.48);
  overflow:hidden;
}

/* 1. Psychological Hero Metric Strip */
.hero-strip{
  flex-shrink:0;
  background:var(--l2);
  border-radius:var(--r-lg);
  padding:16px 22px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:14px;
  flex-wrap:wrap;
}
.metric-main{
  display:flex;
  align-items:baseline;
  gap:12px;
  flex-wrap:wrap;
}
.tok-big{
  font-family:var(--mono);
  font-size:clamp(24px,2.6vw,38px);
  font-weight:600;
  letter-spacing:-0.03em;
  line-height:1.08;
}
.tok-dim{color:var(--ink-3)}
.tok-arrow{color:var(--ice);font-weight:500}
.tok-new{color:var(--accent)}

.metric-pills{
  display:flex;
  align-items:center;
  gap:8px;
  flex-wrap:wrap;
}
.m-pill{
  height:36px;
  padding:0 15px;
  border-radius:var(--pill);
  background:var(--l3);
  font-family:var(--mono);
  font-size:13.5px;
  font-weight:600;
  color:var(--ink);
  display:inline-flex;
  align-items:center;
}
.m-pill.is-save{background:var(--add-bg);color:var(--add-ink)}
.m-pill.is-drop{background:var(--drop-bg);color:var(--drop-ink)}

/* Visual Compression Bar inside Hero Strip */
.bar-wrap{
  width:100%;
  height:8px;
  border-radius:var(--pill);
  background:var(--l1);
  overflow:hidden;
}
.bar-fill{
  height:100%;
  border-radius:var(--pill);
  background:linear-gradient(90deg, var(--ice), var(--accent));
  transition:width .6s cubic-bezier(.22,1,.36,1);
}

/* 2. Golden Ratio Split: fills remaining screen height cleanly */
.golden-grid{
  flex:1;
  min-height:0;
  display:grid;
  grid-template-columns:1.618fr 1fr;
  gap:16px;
  align-items:stretch;
}

.hub-left,
.hub-right{
  display:flex;
  flex-direction:column;
  gap:12px;
  min-width:0;
  min-height:0;
}

/* Tall Full-Round Query Composer */
.composer{
  flex-shrink:0;
  background:var(--l2);
  border-radius:var(--pill);
  padding:6px 6px 6px 22px;
  display:flex;
  align-items:center;
  gap:10px;
  transition:background .16s ease;
}
.composer:focus-within{background:var(--l3)}
.composer input{
  flex:1;
  min-width:0;
  background:transparent;
  color:var(--ink);
  font-family:var(--sans);
  font-size:16px;
  font-weight:500;
}
.composer input::placeholder{color:var(--ink-3)}

/* Quick Alternative Questions */
.q-chips{
  flex-shrink:0;
  display:flex;
  flex-wrap:wrap;
  gap:8px;
}
.q-chip{
  height:34px;
  padding:0 14px;
  border-radius:var(--pill);
  background:var(--l2);
  color:var(--ink-2);
  font-family:var(--sans);
  font-size:13px;
  font-weight:500;
  cursor:pointer;
  transition:background .14s,color .14s;
}
.q-chip:hover{background:var(--l3);color:var(--ink)}

/* Unified Mode Switcher inside Left Hub */
.mode-bar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  flex-wrap:wrap;
}
.tabs{
  display:flex;
  gap:8px;
  flex-wrap:wrap;
}
.tab-btn{
  height:38px;
  padding:0 18px;
  border-radius:var(--pill);
  background:var(--l2);
  color:var(--ink-2);
  font-family:var(--sans);
  font-size:13.5px;
  font-weight:600;
  cursor:pointer;
  transition:background .14s,color .14s;
}
.tab-btn:hover{background:var(--l3);color:var(--ink)}
.tab-btn.active{background:var(--l4);color:var(--ink)}

/* Primary Surface Card — fills available height, scrolls internally if long */
.surface{
  flex:1;
  min-height:0;
  background:var(--l2);
  border-radius:var(--r-lg);
  padding:20px 22px;
  display:flex;
  flex-direction:column;
  justify-content:space-between;
  gap:14px;
  overflow:auto;
}
.answer-text{
  font-size:17px;
  line-height:1.65;
  color:var(--ink);
  font-weight:400;
  white-space:pre-wrap;
  overflow:auto;
}
.answer-foot{
  flex-shrink:0;
  display:flex;
  align-items:center;
  gap:8px;
  flex-wrap:wrap;
}
.kv-pill{
  height:34px;
  padding:0 14px;
  border-radius:var(--pill);
  background:var(--l1);
  color:var(--ink-2);
  font-family:var(--mono);
  font-size:12.5px;
  display:inline-flex;
  align-items:center;
  gap:6px;
}
.kv-pill strong{color:var(--ink);font-weight:600}

/* Data / Tools / JSON Panels inside Unified Surface */
.panel-hidden{display:none !important}
.data-bar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  flex-wrap:wrap;
}
.data-stat{
  font-family:var(--mono);
  font-size:13px;
  color:var(--ice);
}
.data-textarea{
  flex:1;
  min-height:120px;
  width:100%;
  resize:none;
  background:var(--l1);
  color:var(--ink);
  border-radius:var(--r-md);
  padding:14px 16px;
  font-family:var(--mono);
  font-size:12.5px;
  line-height:1.5;
}
.tools-wrap{
  display:flex;
  flex-wrap:wrap;
  gap:8px;
}
.tool-item{
  height:40px;
  padding:0 16px;
  border-radius:var(--pill);
  background:var(--l3);
  color:var(--ink);
  font-family:var(--mono);
  font-size:13px;
  display:inline-flex;
  align-items:center;
  gap:10px;
  cursor:pointer;
}
.tool-item.off{background:var(--l1);color:var(--ink-3);text-decoration:line-through}
.tool-x{
  background:transparent;
  color:var(--ink-3);
  font-size:16px;
  cursor:pointer;
}
.tool-x:hover{color:var(--ink)}
.inline-add{
  flex-shrink:0;
  display:flex;
  gap:8px;
}
.pill-input{
  flex:1;
  min-width:0;
  height:42px;
  padding:0 18px;
  border-radius:var(--pill);
  background:var(--l1);
  color:var(--ink);
  font-family:var(--sans);
  font-size:14px;
}
.pill-input::placeholder{color:var(--ink-3)}
.json-pre{
  flex:1;
  min-height:0;
  background:var(--l1);
  border-radius:var(--r-md);
  padding:16px;
  font-family:var(--mono);
  font-size:12.5px;
  line-height:1.5;
  color:var(--ink-2);
  overflow:auto;
}

/* Right 38.2%: Live State Ledger — fills available height */
.ledger{
  flex:1;
  min-height:0;
  background:var(--l2);
  border-radius:var(--r-lg);
  padding:18px;
  display:flex;
  flex-direction:column;
  gap:12px;
  overflow:hidden;
}
.ledger-top{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
}
.ledger-title{
  font-size:15.5px;
  font-weight:700;
  letter-spacing:-0.015em;
}
.fold-btn{
  height:32px;
  padding:0 14px;
  border-radius:var(--pill);
  background:var(--drop-bg);
  color:var(--drop-ink);
  font-family:var(--mono);
  font-size:12px;
  font-weight:600;
  cursor:pointer;
  display:none;
}
.fold-btn.show{display:inline-flex;align-items:center;gap:6px}

.diff-list{
  flex:1;
  min-height:0;
  overflow-y:auto;
  display:flex;
  flex-direction:column;
  gap:8px;
  padding-right:2px;
}
.diff-item{
  flex-shrink:0;
  border-radius:var(--r-md);
  padding:11px 14px;
  display:flex;
  align-items:flex-start;
  gap:10px;
  font-size:13.5px;
  line-height:1.42;
  transition:max-height .45s cubic-bezier(.22,1,.36,1),
             opacity .32s ease,
             padding .4s ease,
             margin .4s ease,
             transform .4s ease;
  max-height:140px;
  overflow:hidden;
  transform-origin:top center;
}
.diff-sign{
  font-family:var(--mono);
  font-weight:700;
  font-size:14px;
  flex-shrink:0;
}
.diff-item.is-add{background:var(--add-bg);color:var(--add-ink)}
.diff-item.is-keep{background:var(--l1);color:var(--ink)}
.diff-item.is-drop{background:var(--drop-bg);color:var(--drop-ink)}
.diff-item.is-drop .diff-txt{text-decoration:line-through}
.diff-item.is-drop.folded{
  max-height:0;
  opacity:0;
  padding-top:0;
  padding-bottom:0;
  margin-top:-8px;
  transform:scaleY(0.7);
}

/* Error pill */
.err-pill{
  flex-shrink:0;
  display:none;
  padding:10px 18px;
  border-radius:var(--pill);
  background:var(--drop-bg);
  color:var(--drop-ink);
  font-size:13.5px;
  font-weight:500;
}
.err-pill.show{display:block}

/* 3. Massive Test Datasets Strip (160K–220K+ chars) */
.datasets{
  flex-shrink:0;
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  gap:12px;
}
.ds-btn{
  text-align:left;
  padding:14px 18px;
  border-radius:var(--r-lg);
  background:var(--l2);
  color:var(--ink);
  cursor:pointer;
  display:flex;
  flex-direction:column;
  gap:4px;
  transition:background .16s ease, transform .14s ease;
}
.ds-btn:hover{background:var(--l3);transform:translateY(-1px)}
.ds-btn.active{background:var(--l4)}
.ds-size{
  font-family:var(--mono);
  font-size:12px;
  font-weight:600;
  color:var(--ice);
}
.ds-name{
  font-size:15px;
  font-weight:700;
  letter-spacing:-0.015em;
}

.running .tok-new{opacity:.55}

/* Custom subtle Space Gray scrollbars inside inner panes */
::-webkit-scrollbar{width:6px;height:6px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--l4);border-radius:999px}

@media (max-width:1020px){
  html,body{height:auto;overflow:auto}
  .shell{height:auto;overflow:visible}
  .monolith{overflow:visible}
  .golden-grid{grid-template-columns:1fr}
  .datasets{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:640px){
  .shell{padding:12px}
  .monolith{padding:14px;border-radius:24px}
  .composer{flex-wrap:wrap;border-radius:24px;padding:10px}
  .btn-hero{width:100%}
  .datasets{grid-template-columns:1fr}
}
</style>
</head>
<body>
<div class="shell" id="root">
  <!-- Minimal Brand Header -->
  <header class="top">
    <div class="brand">
      <div class="brand-dot" aria-hidden="true">
        <svg width="17" height="17" viewBox="0 0 18 18" fill="none">
          <path d="M3 5h12M3 9h8.5M3 13h5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
      </div>
      <span>StateFold</span>
    </div>
    <div class="top-meta">
      <div class="status-pill"><span class="dot-live"></span><span id="healthText">bağlanıyor</span></div>
      <button class="btn" onclick="resetSession()">Sıfırla</button>
    </div>
  </header>

  <!-- Single Unified Monolith -->
  <main class="monolith">
    <!-- 1. Instant Startup Metric Bar -->
    <section class="hero-strip">
      <div class="metric-main">
        <span class="tok-big tok-dim" id="tokRaw">52.4K tok</span>
        <span class="tok-big tok-arrow">→</span>
        <span class="tok-big tok-new" id="tokFold">24 tok</span>
      </div>
      <div class="metric-pills">
        <span class="m-pill is-save" id="pillSave">−99.9%</span>
        <span class="m-pill" id="pillRatio">2183×</span>
        <span class="m-pill is-save" id="pillAdd">+4</span>
        <span class="m-pill is-drop" id="pillDrop">−2</span>
      </div>
      <div class="bar-wrap"><div class="bar-fill" id="barFill" style="width:4%"></div></div>
    </section>

    <div class="err-pill" id="errPill"></div>

    <!-- 2. Golden Ratio Unified Core (61.8% / 38.2%) -->
    <section class="golden-grid">
      <!-- 61.8% Action + AI Output + Unified Data/Tools/JSON -->
      <div class="hub-left">
        <div class="composer">
          <input id="queryInput" placeholder="Bu devasa veriden istediğin soruyu sor..." onkeydown="if(event.key==='Enter')runFold()">
          <button class="btn btn-hero" id="runBtn" onclick="runFold()">Çalıştır</button>
        </div>

        <div class="q-chips" id="qChips"></div>

        <div class="mode-bar">
          <div class="tabs">
            <button class="tab-btn active" id="tAnswer" onclick="setTab('answer')">Yanıt</button>
            <button class="tab-btn" id="tData" onclick="setTab('data')">Veri <span id="dataSizeBadge"></span></button>
            <button class="tab-btn" id="tTools" onclick="setTab('tools')">Araçlar</button>
            <button class="tab-btn" id="tJson" onclick="setTab('json')">JSON</button>
          </div>
          <button class="btn btn-soft" onclick="document.getElementById('fileInput').click()">+ Dosya Yükle</button>
          <input type="file" id="fileInput" hidden multiple accept=".txt,.md,.json,.log,.py,.js,.ts,.csv,.yaml,.yml" onchange="handleFiles(this.files)">
        </div>

        <!-- Tab: AI Answer -->
        <div class="surface" id="pAnswer">
          <div class="answer-text" id="foldText"></div>
          <div class="answer-foot">
            <span class="kv-pill">rota <strong id="mRoute">local_action</strong></span>
            <span class="kv-pill">araç <strong id="mTool">update_email</strong></span>
            <span class="kv-pill">süre <strong id="mLatency">hazır</strong></span>
            <span class="kv-pill">güven <strong id="mConf">0.96</strong></span>
          </div>
        </div>

        <!-- Tab: Massive Raw Data -->
        <div class="surface panel-hidden" id="pData">
          <div class="data-bar">
            <span class="data-stat" id="dataStat">0 karakter</span>
            <button class="btn btn-soft" onclick="clearData()">Temizle</button>
          </div>
          <textarea class="data-textarea" id="rawDataInput" oninput="syncDataStats()"></textarea>
        </div>

        <!-- Tab: Tools -->
        <div class="surface panel-hidden" id="pTools">
          <div class="tools-wrap" id="toolsWrap"></div>
          <div class="inline-add">
            <input class="pill-input" id="newToolInput" placeholder="yeni_arac_ekle" onkeydown="if(event.key==='Enter')addTool()">
            <button class="btn" onclick="addTool()">Ekle</button>
          </div>
        </div>

        <!-- Tab: JSON -->
        <div class="surface panel-hidden" id="pJson">
          <div class="data-bar">
            <span class="data-stat">POST /v1/statefold</span>
            <button class="btn btn-soft" onclick="copyJson()">Kopyala</button>
          </div>
          <pre class="json-pre" id="jsonPre">{}</pre>
        </div>
      </div>

      <!-- 38.2% Live State Ledger (ADD / DROP + Fold Animation) -->
      <aside class="hub-right">
        <div class="ledger">
          <div class="ledger-top">
            <span class="ledger-title">Hafıza</span>
            <button class="fold-btn" id="foldBtn" onclick="toggleDrops()"></button>
          </div>
          <div class="diff-list" id="diffList"></div>
          <div class="inline-add">
            <input class="pill-input" id="manualFact" placeholder="+ Hafıza ekle" onkeydown="if(event.key==='Enter')addFact()">
            <button class="btn" onclick="addFact()">Ekle</button>
          </div>
        </div>
      </aside>
    </section>

    <!-- 3. Extreme-Scale Interactive Datasets (160K - 220K+ chars) -->
    <section class="datasets" id="datasetsGrid"></section>
  </main>
</div>

<script>
/* Extreme-scale realistic dataset generators (160K - 220K+ characters each) */
function buildSupportArchive() {
  const parts = [];
  for (let i = 1; i <= 1400; i++) {
    parts.push(`[2026-10-${String((i % 28) + 1).padStart(2, '0')} 09:${String(i % 60).padStart(2, '0')}] TICKET #${10000 + i} | status=closed | plan=starter | region=TR-IST | note=rutin fatura sorgusu ve otomatik PDF gonderimi tamamlandi.`);
    if (i === 420) {
      parts.push(`[2026-11-02 11:14] TICKET #4821 | musteri=Ahmet Kaya | eski_email=ahmet@eski.com | plan=Pro | aylik_ucret=1490 TL | durum=eski adresle kayitli`);
    }
    if (i === 890) {
      parts.push(`[2026-11-18 14:32] TICKET #4821 GUNCELLEME | musteri=Ahmet Kaya | yeni_email=ahmet@yeni.com | eski_email=ahmet@eski.com iptal edildi | plan=Enterprise yukseltildi | yeni_aylik_ucret=4200 TL`);
    }
    if (i === 1150) {
      parts.push(`[2026-11-24 16:45] IADE TALEBI #9904 | musteri=Zeynep Demir | tutar=2850 TL | neden=cift cekim | onay=finans_onaylandi | iade_durumu=bekliyor`);
    }
  }
  return parts.join('\n');
}

function buildSecurityArchive() {
  const parts = [];
  for (let i = 1; i <= 1900; i++) {
    parts.push(`[2026-11-27 ${String(i % 24).padStart(2, '0')}:${String(i % 60).padStart(2, '0')}:12] INFO svc=edge-gw-${(i % 6) + 1} req=${50000 + i} latency=${12 + (i % 9)}ms status=200 ok`);
    if (i === 510) {
      parts.push(`[2026-11-27 09:10:04] ALERT svc=ssh-bastion src_ip=103.45.67.89 event=brute_force failed_attempts=847 target_user=root action_required=block_ip`);
    }
    if (i === 1040) {
      parts.push(`[2026-11-27 09:15:22] AUDIT svc=iam user=deploy-bot old_role=admin new_role=deployer reason=least_privilege_enforcement`);
    }
    if (i === 1520) {
      parts.push(`[2026-11-27 09:42:18] ALERT svc=api-key-vault leaked_key_id=key_live_9918a status=rotated_to_key_live_4402z affected_service=billing-worker`);
    }
  }
  return parts.join('\n');
}

function buildBoardArchive() {
  const parts = [];
  for (let i = 1; i <= 1250; i++) {
    parts.push(`[Sprint-${(i % 36) + 1} Notu #${i}] Ekip guncellemesi: API gecikme izleme, rutin QA kosulari, dokumantasyon gozden gecirmesi ve haftalik senkronizasyon kaydi tamamlandi.`);
    if (i === 310) {
      parts.push(`[Yonetim Karari - Ekim] Lansman tarihi=15 Mayis | pazarlama_butcesi=40.000 TL | fiyatlandirma=29 USD/ay | urun_lideri=Mert`);
    }
    if (i === 780) {
      parts.push(`[Yonetim Karari - Kasim Revizyonu] Lansman tarihi 15 Mayis'tan 28 Mayis'a ertelendi | pazarlama_butcesi 65.000 TL'ye cikarildi | fiyatlandirma=39 USD/ay oldu | urun_lideri=Elif olarak degisti`);
    }
    if (i === 1120) {
      parts.push(`[Yatirimci Sunumu Hedefi] Seed turu hedefi=1.2M USD | kapanis_hedefi=Temmuz 2026 | odak_pazar=Avrupa ve ABD B2B AI ekipleri`);
    }
  }
  return parts.join('\n');
}

function buildIncidentArchive() {
  const parts = [];
  for (let i = 1; i <= 1650; i++) {
    parts.push(`[2026-11-26 22:${String(i % 60).padStart(2, '0')}] worker-${(i % 12) + 1} queue_depth=${i % 40} cpu=${24 + (i % 15)}% mem=1.4GB heartbeat=ok`);
    if (i === 600) {
      parts.push(`[2026-11-26 23:04:11] ERROR svc=checkout-api commit=a94f21c exception=TimeoutError db_pool_exhausted max_conn=20 active_conn=20 p99_latency=14800ms`);
    }
    if (i === 1180) {
      parts.push(`[2026-11-26 23:19:40] HOTFIX commit=d71e88b author=Can change=db_pool_max_conn_increased_20_to_120_and_idle_timeout_30s result=p99_dropped_to_140ms`);
    }
    if (i === 1490) {
      parts.push(`[2026-11-26 23:35:00] POSTMORTEM_ACTION_ITEM owner=infra-team deadline=2026-12-03 task=add_pgbouncer_and_circuit_breaker`);
    }
  }
  return parts.join('\n');
}

const DATASETS = [
  {
    id: 'support',
    name: 'Kurumsal Destek Arşivi',
    sizeLabel: '185K karakter',
    domain: 'support',
    tools: ['update_email', 'refund_payment', 'upgrade_plan'],
    build: buildSupportArchive,
    questions: [
      'Ahmet Kaya’nın güncel e-postası, planı ve yeni ücreti nedir?',
      'Zeynep Demir’in iade talebi tutarı ve durumu nedir?',
      'Sipariş #4821 için hangi eski bilgiler geçersiz oldu?'
    ],
    preview: {
      raw_tokens: 52400,
      fold_tokens: 24,
      compression_ratio: 2183.3,
      latency_ms: null,
      output: {
        state: [
          { op: 'DROP', text: 'Eski e-posta: ahmet@eski.com' },
          { op: 'DROP', text: 'Eski plan: Pro (1490 TL)' },
          { op: 'ADD', text: 'Güncel e-posta: ahmet@yeni.com' },
          { op: 'ADD', text: 'Güncel plan: Enterprise (4200 TL/ay)' },
          { op: 'ADD', text: 'Müşteri: Ahmet Kaya (#4821)' },
          { op: 'ADD', text: 'İade bekliyor: Zeynep Demir (#9904, 2850 TL)' }
        ],
        fold: 'Ahmet Kaya’nın (#4821) güncel e-posta adresi ahmet@yeni.com, güncel planı Enterprise ve aylık ücreti 4.200 TL’dir. Eski e-posta ve Pro plan kayıtları geçersiz kılınmıştır.',
        decision: { route: 'local_action', tool: 'update_email', confidence: 0.96 }
      }
    }
  },
  {
    id: 'security',
    name: 'Üretim Güvenlik Logu',
    sizeLabel: '220K karakter',
    domain: 'security',
    tools: ['block_ip', 'revoke_key', 'audit_iam'],
    build: buildSecurityArchive,
    questions: [
      'Saldırgan IP adresi nedir ve hangi aksiyon alınmalı?',
      'deploy-bot yetkisi nasıl değişti?',
      'Sızan API anahtarı hangisi ve yeni anahtar ID’si nedir?'
    ]
  },
  {
    id: 'board',
    name: 'Yönetim & Sprint Arşivi',
    sizeLabel: '165K karakter',
    domain: 'general',
    tools: ['update_roadmap', 'notify_team'],
    build: buildBoardArchive,
    questions: [
      'Güncel lansman tarihi, bütçe, fiyat ve ürün lideri kim?',
      'Seed yatırım hedefi ve odak pazar nedir?',
      'Ekim kararlarından hangileri Kasım’da değişti?'
    ]
  },
  {
    id: 'incident',
    name: 'Production Incident Logu',
    sizeLabel: '195K karakter',
    domain: 'coding',
    tools: ['rollback_deploy', 'open_incident'],
    build: buildIncidentArchive,
    questions: [
      'Kesintinin kök nedeni ve hatayı çözen hotfix commit nedir?',
      'Hotfix sonrası p99 gecikmesi kaç ms’ye düştü?',
      'Postmortem aksiyon maddesi ve son tarihi nedir?'
    ]
  }
];

let activeDatasetId = 'support';
let rawData = '';
let tools = [];
let activeFacts = [];
let lastAdded = [];
let lastDropped = [];
let dropsFolded = false;
let sessionId = null;

function fmtTok(n) {
  n = Number(n || 0);
  if (n >= 1000) return `${(n / 1000).toFixed(1)}K tok`;
  return `${Math.round(n)} tok`;
}

function esc(s) {
  return String(s || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function renderDatasets() {
  document.getElementById('datasetsGrid').innerHTML = DATASETS.map(ds => `
    <button class="ds-btn ${ds.id === activeDatasetId ? 'active' : ''}" onclick="loadDataset('${ds.id}', true)">
      <span class="ds-size">${ds.sizeLabel}</span>
      <span class="ds-name">${esc(ds.name)}</span>
    </button>
  `).join('');
}

function renderQuickQuestions(ds) {
  document.getElementById('qChips').innerHTML = (ds.questions || []).map((q, idx) => `
    <button class="q-chip" onclick="useQuestion(${idx})">${esc(q)}</button>
  `).join('');
}

function useQuestion(idx) {
  const ds = DATASETS.find(x => x.id === activeDatasetId);
  if (!ds || !ds.questions[idx]) return;
  document.getElementById('queryInput').value = ds.questions[idx];
  runFold();
}

function renderTools() {
  document.getElementById('toolsWrap').innerHTML = tools.map((t, i) => `
    <div class="tool-item ${t.enabled ? '' : 'off'}" onclick="toggleTool(${i})">
      <span>${esc(t.name)}</span>
      <button class="tool-x" onclick="event.stopPropagation();removeTool(${i})">×</button>
    </div>
  `).join('');
}

function toggleTool(i) { tools[i].enabled = !tools[i].enabled; renderTools(); }
function removeTool(i) { tools.splice(i, 1); renderTools(); }
function addTool() {
  const inp = document.getElementById('newToolInput');
  const v = inp.value.trim().replace(/\s+/g, '_');
  if (!v) return;
  if (!tools.some(t => t.name === v)) tools.push({ name: v, enabled: true });
  inp.value = '';
  renderTools();
}

function syncDataStats() {
  rawData = document.getElementById('rawDataInput').value;
  const k = rawData.length >= 1000 ? `${Math.round(rawData.length / 1000)}K` : `${rawData.length}`;
  document.getElementById('dataSizeBadge').textContent = `(${k})`;
  document.getElementById('dataStat').textContent = `${rawData.length.toLocaleString('tr-TR')} karakter · ~${fmtTok(rawData.length / 3.5)}`;
}

function clearData() {
  document.getElementById('rawDataInput').value = '';
  syncDataStats();
}

function handleFiles(files) {
  Array.from(files || []).forEach(f => {
    const r = new FileReader();
    r.onload = () => {
      const cur = document.getElementById('rawDataInput').value;
      document.getElementById('rawDataInput').value = (cur ? cur + '\n\n' : '') + `[${f.name}]\n` + String(r.result || '');
      syncDataStats();
      setTab('data');
    };
    r.readAsText(f);
  });
  document.getElementById('fileInput').value = '';
}

function setTab(name) {
  ['answer', 'data', 'tools', 'json'].forEach(k => {
    const cap = k[0].toUpperCase() + k.slice(1);
    document.getElementById('t' + cap).classList.toggle('active', k === name);
    document.getElementById('p' + cap).classList.toggle('panel-hidden', k !== name);
  });
}

function renderLedger(animateFold = false) {
  const list = document.getElementById('diffList');
  const btn = document.getElementById('foldBtn');
  const addSet = new Set(lastAdded);

  const rows = [
    ...lastDropped.map(text => ({ kind: 'drop', text })),
    ...activeFacts.map(text => ({ kind: addSet.has(text) ? 'add' : 'keep', text }))
  ];

  list.innerHTML = rows.map(r => {
    if (r.kind === 'drop') {
      return `<div class="diff-item is-drop ${dropsFolded ? 'folded' : ''}"><span class="diff-sign">−</span><span class="diff-txt">${esc(r.text)}</span></div>`;
    }
    if (r.kind === 'add') {
      return `<div class="diff-item is-add"><span class="diff-sign">+</span><span class="diff-txt">${esc(r.text)}</span></div>`;
    }
    return `<div class="diff-item is-keep"><span class="diff-sign">·</span><span class="diff-txt">${esc(r.text)}</span></div>`;
  }).join('');

  if (lastDropped.length > 0) {
    btn.classList.add('show');
    btn.textContent = dropsFolded ? `${lastDropped.length} katlandı · aç` : `${lastDropped.length} düşürüldü · katla`;
  } else {
    btn.classList.remove('show');
  }

  if (animateFold && lastDropped.length > 0) {
    dropsFolded = false;
    btn.classList.add('show');
    btn.textContent = 'katlanıyor...';
    setTimeout(() => {
      dropsFolded = true;
      document.querySelectorAll('.diff-item.is-drop').forEach(el => el.classList.add('folded'));
      btn.textContent = `${lastDropped.length} katlandı · aç`;
    }, 650);
  }
}

function toggleDrops() {
  dropsFolded = !dropsFolded;
  document.querySelectorAll('.diff-item.is-drop').forEach(el => el.classList.toggle('folded', dropsFolded));
  const btn = document.getElementById('foldBtn');
  btn.textContent = dropsFolded ? `${lastDropped.length} katlandı · aç` : `${lastDropped.length} düşürüldü · katla`;
}

function addFact() {
  const inp = document.getElementById('manualFact');
  const v = inp.value.trim();
  if (!v) return;
  if (!activeFacts.includes(v)) {
    activeFacts.push(v);
    lastAdded.push(v);
  }
  inp.value = '';
  renderLedger(false);
}

function applyResult(data, isPreview = false) {
  const out = data.output || {};
  const ops = Array.isArray(out.state) ? out.state : [];
  const added = ops.filter(o => o.op === 'ADD').map(o => o.text);
  const dropped = ops.filter(o => o.op === 'DROP').map(o => o.text);

  lastAdded = added;
  lastDropped = dropped;

  if (isPreview) {
    activeFacts = [...added];
  } else {
    const dSet = new Set(dropped.map(x => x.toLowerCase()));
    activeFacts = activeFacts.filter(f => !dSet.has(f.toLowerCase()));
    added.forEach(a => {
      if (!activeFacts.some(f => f.toLowerCase() === a.toLowerCase())) activeFacts.push(a);
    });
  }

  const rawT = Number(data.raw_tokens || 1);
  const foldT = Number(data.fold_tokens || 1);
  const savePct = Math.max(0, (1 - foldT / Math.max(1, rawT)) * 100);
  const ratio = Number(data.compression_ratio || rawT / Math.max(1, foldT));

  document.getElementById('tokRaw').textContent = fmtTok(rawT);
  document.getElementById('tokFold').textContent = fmtTok(foldT);
  document.getElementById('pillSave').textContent = `−${savePct >= 99 ? savePct.toFixed(1) : Math.round(savePct)}%`;
  document.getElementById('pillRatio').textContent = `${ratio >= 10 ? Math.round(ratio) : ratio.toFixed(1)}×`;
  document.getElementById('pillAdd').textContent = `+${added.length}`;
  document.getElementById('pillDrop').textContent = `−${dropped.length}`;

  const pctWidth = Math.min(100, Math.max(3, Math.round((foldT / Math.max(1, rawT)) * 100)));
  document.getElementById('barFill').style.width = `${pctWidth}%`;

  document.getElementById('foldText').textContent = out.fold || '—';
  const dec = out.decision || {};
  document.getElementById('mRoute').textContent = dec.route || '—';
  document.getElementById('mTool').textContent = dec.tool || 'yok';
  document.getElementById('mLatency').textContent = data.latency_ms != null ? `${Math.round(data.latency_ms)} ms` : 'hazır';
  document.getElementById('mConf').textContent = dec.confidence != null ? Number(dec.confidence).toFixed(2) : '—';

  document.getElementById('jsonPre').textContent = JSON.stringify(data, null, 2);
  dropsFolded = false;
  renderLedger(!isPreview && dropped.length > 0);
}

function loadDataset(id, autoRun = false) {
  const ds = DATASETS.find(x => x.id === id);
  if (!ds) return;
  activeDatasetId = id;
  rawData = ds.build();
  document.getElementById('rawDataInput').value = rawData;
  syncDataStats();
  tools = (ds.tools || []).map(name => ({ name, enabled: true }));
  renderTools();
  renderDatasets();
  renderQuickQuestions(ds);
  document.getElementById('queryInput').value = ds.questions[0];

  if (autoRun) {
    sessionId = null;
    activeFacts = [];
    setTab('answer');
    runFold();
  } else if (ds.preview) {
    applyResult(ds.preview, true);
  }
}

async function runFold() {
  const err = document.getElementById('errPill');
  err.classList.remove('show');

  const query = document.getElementById('queryInput').value.trim();
  const ctx = document.getElementById('rawDataInput').value.trim() || query;
  if (!query) return;

  const ds = DATASETS.find(x => x.id === activeDatasetId);
  const btn = document.getElementById('runBtn');
  const root = document.getElementById('root');
  btn.disabled = true;
  btn.textContent = 'Çalışıyor...';
  root.classList.add('running');

  try {
    const res = await fetch('/v1/statefold', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        raw_context: ctx,
        query,
        domain: ds ? ds.domain : 'general',
        tools: tools.filter(t => t.enabled).map(t => t.name),
        current_state: activeFacts,
        session_id: sessionId || 'new'
      })
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    if (data.session_id) sessionId = data.session_id;
    setTab('answer');
    applyResult(data, false);
  } catch (e) {
    err.textContent = e.message;
    err.classList.add('show');
  } finally {
    btn.disabled = false;
    btn.textContent = 'Çalıştır';
    root.classList.remove('running');
  }
}

function resetSession() {
  sessionId = null;
  activeFacts = [];
  lastAdded = [];
  lastDropped = [];
  dropsFolded = false;
  renderLedger(false);
}

function copyJson() {
  navigator.clipboard.writeText(document.getElementById('jsonPre').textContent || '');
}

async function loadHealth() {
  try {
    const h = await (await fetch('/health')).json();
    document.getElementById('healthText').textContent = `${h.model || 'ai'} · ${h.vram_mode || 'low'}`;
  } catch (_) {
    document.getElementById('healthText').textContent = 'çevrimdışı';
  }
}

loadHealth();
loadDataset('support', false);
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
