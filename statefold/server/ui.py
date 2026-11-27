"""StateFold UI — Editorial Poster Edition (Inspired by Hands off. / Hackathon Case)."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StateFold.</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%231D2129'/%3E%3Ccircle cx='16' cy='16' r='9' fill='%23C9CDD4'/%3E%3Crect x='10' y='13' width='12' height='6' rx='3' fill='%231D2129'/%3E%3Ccircle cx='13.5' cy='16' r='1.4' fill='%23F3C13A'/%3E%3Ccircle cx='18.5' cy='16' r='1.4' fill='%23F3C13A'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}

:root{
  /* Poster Editorial Palette */
  --paper:#DFE2E7;
  --paper-hi:#E7E9EE;
  --paper-lo:#D4D8DF;
  --ink:#1D2129;
  --ink-2:#3C424F;
  --ink-3:#666E7E;
  --rule:#2A2F3A;
  --rule-soft:rgba(29,33,41,0.18);

  /* Signature Poster Accents */
  --crimson:#8F263B;
  --ochre:#DFA032;
  --ochre-hi:#E8AE44;
  --tag-bg:#252A34;
  --tag-fg:#EAECEF;

  /* Semantic ADD / DROP diff tones */
  --add-bg:rgba(25,108,62,0.12);
  --add-ink:#145A32;
  --drop-bg:rgba(143,38,59,0.12);
  --drop-ink:#8F263B;

  --display:'Archivo Black',Impact,sans-serif;
  --sans:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --mono:'Space Mono',ui-monospace,monospace;
}

html,body{
  height:100%;
  width:100%;
  overflow:hidden;
  background-color:var(--paper);
  background-image:
    radial-gradient(rgba(29,33,41,0.04) 1px, transparent 0),
    linear-gradient(180deg, #E5E7EC 0%, #DCDFE5 100%);
  background-size:16px 16px, 100% 100%;
  color:var(--ink);
  font-family:var(--sans);
  font-size:14.5px;
  line-height:1.45;
  -webkit-font-smoothing:antialiased;
}

.page{
  height:100vh;
  width:100%;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}

/* 1. Editorial Masthead (top strip + hairline rule) */
.masthead{
  flex-shrink:0;
  padding:12px 28px 10px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:16px;
}
.mast-left{
  display:flex;
  align-items:center;
  gap:10px;
  font-weight:800;
  font-size:14px;
  letter-spacing:-0.01em;
}
.mast-x{
  font-family:var(--mono);
  color:var(--ink-3);
  font-size:12px;
}
.mast-right{
  display:flex;
  align-items:center;
  gap:12px;
  font-family:var(--mono);
  font-size:11px;
  letter-spacing:0.06em;
  text-transform:uppercase;
  color:var(--ink-2);
}
.mast-rule{
  margin:0 28px;
  height:1px;
  background:var(--rule);
  opacity:.55;
  flex-shrink:0;
}

/* 2. Hero Title + Instant Token Metric Row */
.hero{
  flex-shrink:0;
  padding:12px 28px 10px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:20px;
  flex-wrap:wrap;
}
.hero-title{
  display:inline-flex;
  align-items:center;
  gap:2px;
  font-family:var(--display);
  font-size:clamp(38px,4.2vw,58px);
  line-height:0.96;
  letter-spacing:-0.03em;
  color:var(--ink);
  user-select:none;
}
.bot-orb{
  width:0.92em;
  height:0.92em;
  display:inline-block;
  margin:0 -0.02em;
  transform:translateY(0.03em);
  filter:drop-shadow(0 4px 6px rgba(29,33,41,0.18));
}
.sq-dot{
  display:inline-block;
  width:0.24em;
  height:0.24em;
  background:var(--crimson);
  margin-left:0.08em;
  align-self:flex-end;
  margin-bottom:0.12em;
}

.hero-metrics{
  display:flex;
  flex-direction:column;
  align-items:flex-end;
  gap:7px;
}
.tok-readout{
  display:flex;
  align-items:baseline;
  gap:10px;
  font-family:var(--display);
  font-size:clamp(22px,2.4vw,32px);
  letter-spacing:-0.02em;
  line-height:1;
}
.tok-old{color:var(--ink-3)}
.tok-arr{color:var(--crimson);font-family:var(--mono);font-size:0.8em}
.tok-new{color:var(--ink)}

/* Poster Dark Slate Tags ("APP", "WEBSITE", "BOT" style) */
.tag-row{
  display:flex;
  align-items:center;
  gap:6px;
  flex-wrap:wrap;
}
.tag{
  display:inline-flex;
  align-items:center;
  height:24px;
  padding:0 9px;
  border-radius:5px;
  background:var(--tag-bg);
  color:var(--tag-fg);
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  letter-spacing:0.05em;
  text-transform:uppercase;
}
.tag.crimson{background:var(--crimson);color:#FFF}
.tag.add{background:var(--add-ink);color:#FFF}
.tag.btn-tag{cursor:pointer;border:none;transition:opacity .12s}
.tag.btn-tag:hover{opacity:.82}

/* 3. Main Twin Editorial Cards (1.618fr : 1fr — fills middle viewport) */
.cards{
  flex:1;
  min-height:0;
  padding:4px 28px 14px;
  display:grid;
  grid-template-columns:1.618fr 1fr;
  gap:16px;
}
.card{
  border:1.25px solid var(--rule);
  border-radius:14px;
  background:rgba(255,255,255,0.22);
  padding:16px 18px;
  display:flex;
  flex-direction:column;
  gap:11px;
  min-height:0;
  overflow:hidden;
}
.card-head{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
}
.eyebrow{
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  letter-spacing:0.08em;
  text-transform:uppercase;
  color:var(--ink-3);
}

/* Query Composer inside Left Card */
.composer{
  flex-shrink:0;
  display:flex;
  align-items:center;
  gap:8px;
  padding:5px 5px 5px 14px;
  border:1.25px solid var(--rule);
  border-radius:10px;
  background:var(--paper-hi);
}
.composer input{
  flex:1;
  min-width:0;
  border:none;
  outline:none;
  background:transparent;
  color:var(--ink);
  font-family:var(--sans);
  font-size:15px;
  font-weight:600;
}
.composer input::placeholder{color:var(--ink-3);font-weight:500}
.run-btn{
  height:38px;
  padding:0 20px;
  border:none;
  border-radius:7px;
  background:var(--ink);
  color:#F5F6F8;
  font-family:var(--display);
  font-size:13px;
  letter-spacing:0.02em;
  cursor:pointer;
  display:inline-flex;
  align-items:center;
  gap:7px;
  transition:transform .12s, background .12s;
  white-space:nowrap;
}
.run-btn:hover:not(:disabled){background:#0E1015}
.run-btn:active{transform:scale(0.98)}
.run-btn:disabled{opacity:.5;cursor:not-allowed}
.run-dot{
  width:7px;
  height:7px;
  background:var(--ochre);
  display:inline-block;
}

/* Quick Alternative Question Chips */
.q-row{
  flex-shrink:0;
  display:flex;
  flex-wrap:wrap;
  gap:6px;
}
.q-btn{
  border:1px solid var(--rule-soft);
  border-radius:6px;
  background:rgba(255,255,255,0.4);
  color:var(--ink-2);
  padding:4px 10px;
  font-family:var(--sans);
  font-size:12px;
  font-weight:600;
  cursor:pointer;
  transition:background .12s, border-color .12s;
}
.q-btn:hover{background:#FFF;border-color:var(--rule);color:var(--ink)}

/* Tab Strip */
.tab-bar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  border-bottom:1px solid var(--rule-soft);
  padding-bottom:8px;
}
.tabs{
  display:flex;
  gap:6px;
  flex-wrap:wrap;
}
.tab{
  height:28px;
  padding:0 11px;
  border-radius:5px;
  border:1px solid transparent;
  background:transparent;
  color:var(--ink-2);
  font-family:var(--mono);
  font-size:11px;
  font-weight:700;
  text-transform:uppercase;
  letter-spacing:0.04em;
  cursor:pointer;
}
.tab:hover{background:rgba(29,33,41,0.07);color:var(--ink)}
.tab.active{background:var(--tag-bg);color:var(--tag-fg)}

.panel{
  flex:1;
  min-height:0;
  display:flex;
  flex-direction:column;
  justify-content:space-between;
  gap:10px;
  overflow:auto;
}
.panel.hidden{display:none}
.answer-txt{
  font-size:15.5px;
  line-height:1.6;
  font-weight:500;
  color:var(--ink);
  white-space:pre-wrap;
  overflow:auto;
}
.data-area{
  flex:1;
  width:100%;
  min-height:120px;
  resize:none;
  border:1px solid var(--rule-soft);
  border-radius:8px;
  background:var(--paper-hi);
  color:var(--ink);
  padding:10px 12px;
  font-family:var(--mono);
  font-size:11.5px;
  line-height:1.5;
  outline:none;
}
.json-pre{
  flex:1;
  min-height:0;
  overflow:auto;
  border:1px solid var(--rule-soft);
  border-radius:8px;
  background:var(--ink);
  color:#E6E8EE;
  padding:12px;
  font-family:var(--mono);
  font-size:11.5px;
  line-height:1.5;
}
.tools-grid{
  display:flex;
  flex-wrap:wrap;
  gap:6px;
}
.tool-badge{
  height:30px;
  padding:0 10px;
  border-radius:5px;
  background:var(--tag-bg);
  color:var(--tag-fg);
  font-family:var(--mono);
  font-size:11.5px;
  display:inline-flex;
  align-items:center;
  gap:8px;
  cursor:pointer;
}
.tool-badge.off{opacity:.42;text-decoration:line-through}
.tool-badge button{border:none;background:transparent;color:inherit;cursor:pointer;font-size:14px}

.inline-row{
  flex-shrink:0;
  display:flex;
  gap:6px;
}
.small-in{
  flex:1;
  min-width:0;
  height:34px;
  padding:0 10px;
  border:1px solid var(--rule-soft);
  border-radius:7px;
  background:var(--paper-hi);
  color:var(--ink);
  font-family:var(--sans);
  font-size:13px;
  outline:none;
}
.small-in:focus{border-color:var(--rule)}
.small-btn{
  height:34px;
  padding:0 12px;
  border:1px solid var(--rule);
  border-radius:7px;
  background:transparent;
  color:var(--ink);
  font-family:var(--mono);
  font-size:11px;
  font-weight:700;
  text-transform:uppercase;
  cursor:pointer;
}
.small-btn:hover{background:var(--ink);color:#FFF}

/* Right Card: State Ledger (ADD / DROP + Fold Animation) */
.diff-list{
  flex:1;
  min-height:0;
  overflow-y:auto;
  display:flex;
  flex-direction:column;
  gap:6px;
  padding-right:2px;
}
.diff-row{
  flex-shrink:0;
  border-radius:7px;
  padding:8px 11px;
  display:flex;
  align-items:flex-start;
  gap:8px;
  font-size:13px;
  font-weight:500;
  line-height:1.4;
  transition:max-height .42s cubic-bezier(.22,1,.36,1),
             opacity .3s ease,
             padding .36s ease,
             margin .36s ease,
             transform .36s ease;
  max-height:120px;
  overflow:hidden;
  transform-origin:top center;
}
.diff-sign{
  font-family:var(--mono);
  font-weight:700;
  flex-shrink:0;
}
.diff-row.is-add{background:var(--add-bg);color:var(--add-ink)}
.diff-row.is-keep{background:rgba(29,33,41,0.06);color:var(--ink)}
.diff-row.is-drop{background:var(--drop-bg);color:var(--drop-ink)}
.diff-row.is-drop .diff-t{text-decoration:line-through}
.diff-row.is-drop.folded{
  max-height:0;
  opacity:0;
  padding-top:0;
  padding-bottom:0;
  margin-top:-6px;
  transform:scaleY(0.7);
}

.err-box{
  display:none;
  padding:7px 10px;
  border-radius:6px;
  background:var(--drop-bg);
  color:var(--drop-ink);
  font-family:var(--mono);
  font-size:11.5px;
}
.err-box.show{display:block}

/* 4. Signature Mustard-Ochre Bottom Band ("How we judge" band from poster) */
.ochre-band{
  flex-shrink:0;
  background:var(--ochre);
  border-top:1.5px solid var(--rule);
  padding:12px 28px 14px;
  display:flex;
  flex-direction:column;
  gap:10px;
}
.ochre-grid{
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  gap:18px;
}
.ds-col{
  text-align:left;
  border:none;
  background:transparent;
  color:var(--ink);
  cursor:pointer;
  padding:6px 8px;
  border-radius:8px;
  transition:background .12s;
  display:flex;
  flex-direction:column;
  gap:3px;
}
.ds-col:hover{background:rgba(29,33,41,0.09)}
.ds-col.active{background:rgba(29,33,41,0.14)}
.ds-top{
  display:flex;
  align-items:baseline;
  justify-content:space-between;
  gap:8px;
}
.ds-name{
  font-weight:800;
  font-size:13.5px;
  letter-spacing:-0.01em;
}
.ds-size{
  font-family:var(--mono);
  font-size:10.5px;
  font-weight:700;
  text-transform:uppercase;
}
.ds-desc{
  font-size:12px;
  color:rgba(29,33,41,0.84);
  line-height:1.35;
}

.ochre-footer{
  border-top:1px solid rgba(29,33,41,0.4);
  padding-top:7px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
}
.ochre-slogan{
  font-family:var(--display);
  font-size:clamp(16px,1.7vw,24px);
  letter-spacing:-0.02em;
  line-height:1;
  text-transform:uppercase;
}

::-webkit-scrollbar{width:6px;height:6px}
::-webkit-scrollbar-thumb{background:rgba(29,33,41,0.25);border-radius:6px}

@media (max-width:1020px){
  html,body,.page{height:auto;overflow:auto}
  .cards{grid-template-columns:1fr}
  .ochre-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
</style>
</head>
<body>
<div class="page" id="root">
  <!-- Editorial Masthead -->
  <header class="masthead">
    <div class="mast-left">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
        <polygon points="12,2 21,19 3,19" fill="#8F263B"/>
        <polygon points="12,7 18,19 6,19" fill="#DFA032"/>
      </svg>
      <span>statefold.ai</span>
      <span class="mast-x">×</span>
      <span>REAL AI RUNTIME</span>
    </div>
    <div class="mast-right">
      <span id="healthMeta">LOW VRAM · CONNECTING</span>
      <button class="tag btn-tag" onclick="resetSession()">SIFIRLA</button>
    </div>
  </header>
  <div class="mast-rule"></div>

  <!-- Hero Display + Instant Metrics -->
  <section class="hero">
    <div class="hero-title" aria-label="StateFold">
      <span>StateF</span>
      <!-- Low-poly Faceted AI Bot Orb (matching the poster's iconic orb) -->
      <svg class="bot-orb" viewBox="0 0 80 80" fill="none" aria-hidden="true">
        <polygon points="40,4 65,16 74,42 62,67 38,76 14,66 6,40 16,15" fill="#B8BDC6"/>
        <polygon points="40,4 65,16 52,30 28,30 16,15" fill="#D5D8DF"/>
        <polygon points="16,15 28,30 14,50 6,40" fill="#AEB4BE"/>
        <polygon points="65,16 74,42 64,52 52,30" fill="#9DA3AE"/>
        <polygon points="14,50 28,58 38,76 14,66" fill="#8F96A2"/>
        <polygon points="64,52 62,67 38,76 52,58" fill="#808794"/>
        <polygon points="28,58 52,58 38,76" fill="#99A0AC"/>
        <rect x="17" y="29" width="46" height="22" rx="11" fill="#232833"/>
        <rect x="21" y="33" width="38" height="14" rx="7" fill="#171B23"/>
        <circle cx="31" cy="40" r="3.6" fill="#F2C23A"/>
        <circle cx="49" cy="40" r="3.6" fill="#F2C23A"/>
      </svg>
      <span>ld</span><span class="sq-dot"></span>
    </div>

    <div class="hero-metrics">
      <div class="tok-readout">
        <span class="tok-old" id="tokRaw">52.4K TOK</span>
        <span class="tok-arr">→</span>
        <span class="tok-new" id="tokFold">24 TOK</span>
      </div>
      <div class="tag-row">
        <span class="tag add" id="tagSave">−99.9%</span>
        <span class="tag" id="tagRatio">2183×</span>
        <span class="tag" id="tagAdd">+4 ADD</span>
        <span class="tag crimson" id="tagDrop">−2 DROP</span>
      </div>
    </div>
  </section>

  <!-- Twin Rounded-Outline Editorial Cards (Golden Ratio 1.618 : 1) -->
  <main class="cards">
    <!-- Left Card: Live AI Query + Answer / Data / Tools / JSON -->
    <section class="card">
      <div class="card-head">
        <span class="eyebrow">REAL AI · ASK ANYTHING IN ANY LANGUAGE</span>
        <button class="tag btn-tag" onclick="document.getElementById('fileInput').click()">+ DOSYA</button>
        <input type="file" id="fileInput" hidden multiple accept=".txt,.md,.json,.log,.py,.js,.ts,.csv,.yaml,.yml" onchange="handleFiles(this.files)">
      </div>

      <div class="composer">
        <input id="queryInput" placeholder="Devasa veriden istediğin soruyu sor..." onkeydown="if(event.key==='Enter')runFold()">
        <button class="run-btn" id="runBtn" onclick="runFold()"><span class="run-dot"></span>ÇALIŞTIR</button>
      </div>

      <div class="q-row" id="qRow"></div>

      <div class="err-box" id="errBox"></div>

      <div class="tab-bar">
        <div class="tabs">
          <button class="tab active" id="tAnswer" onclick="setTab('answer')">YANIT</button>
          <button class="tab" id="tData" onclick="setTab('data')">VERİ <span id="dataBadge"></span></button>
          <button class="tab" id="tTools" onclick="setTab('tools')">ARAÇLAR</button>
          <button class="tab" id="tJson" onclick="setTab('json')">JSON</button>
        </div>
        <div class="tag-row">
          <span class="tag" id="mRoute">LOCAL_ACTION</span>
          <span class="tag crimson" id="mTool">UPDATE_EMAIL</span>
          <span class="tag" id="mLatency">HAZIR</span>
        </div>
      </div>

      <div class="panel" id="pAnswer">
        <div class="answer-txt" id="foldText"></div>
      </div>

      <div class="panel hidden" id="pData">
        <textarea class="data-area" id="rawDataInput" oninput="syncDataStats()"></textarea>
      </div>

      <div class="panel hidden" id="pTools">
        <div class="tools-grid" id="toolsGrid"></div>
        <div class="inline-row">
          <input class="small-in" id="newToolInput" placeholder="yeni_arac_adi" onkeydown="if(event.key==='Enter')addTool()">
          <button class="small-btn" onclick="addTool()">EKLE</button>
        </div>
      </div>

      <div class="panel hidden" id="pJson">
        <pre class="json-pre" id="jsonPre">{}</pre>
      </div>
    </section>

    <!-- Right Card: State Ledger (ADD / DROP + Fold Animation) -->
    <aside class="card">
      <div class="card-head">
        <span class="eyebrow">STATE LEDGER · ADD / DROP</span>
        <button class="tag crimson btn-tag" id="foldBtn" style="display:none" onclick="toggleDrops()"></button>
      </div>
      <div class="diff-list" id="diffList"></div>
      <div class="inline-row">
        <input class="small-in" id="manualFact" placeholder="+ Deftere hafıza satırı ekle" onkeydown="if(event.key==='Enter')addFact()">
        <button class="small-btn" onclick="addFact()">EKLE</button>
      </div>
    </aside>
  </main>

  <!-- Signature Mustard-Ochre Bottom Band (Massive 165K–220K+ Test Archives) -->
  <footer class="ochre-band">
    <div class="ochre-grid" id="ochreGrid"></div>
    <div class="ochre-footer">
      <span class="ochre-slogan">200K+ CONTEXT → 24 TOKENS. ZERO CRASH.</span>
      <div class="tag-row">
        <span class="tag">API</span>
        <span class="tag">MCP</span>
        <span class="tag">RAG</span>
        <span class="tag">LOW VRAM</span>
      </div>
    </div>
  </footer>
</div>

<script>
function buildSupportArchive() {
  const parts = [];
  for (let i = 1; i <= 1400; i++) {
    parts.push(`[2026-10-${String((i % 28) + 1).padStart(2, '0')} 09:${String(i % 60).padStart(2, '0')}] TICKET #${10000 + i} | status=closed | plan=starter | region=TR-IST | note=rutin fatura sorgusu ve otomatik PDF gonderimi tamamlandi.`);
    if (i === 420) parts.push(`[2026-11-02 11:14] TICKET #4821 | musteri=Ahmet Kaya | eski_email=ahmet@eski.com | plan=Pro | aylik_ucret=1490 TL`);
    if (i === 890) parts.push(`[2026-11-18 14:32] TICKET #4821 GUNCELLEME | musteri=Ahmet Kaya | yeni_email=ahmet@yeni.com | eski_email=ahmet@eski.com iptal edildi | plan=Enterprise yukseltildi | yeni_aylik_ucret=4200 TL`);
    if (i === 1150) parts.push(`[2026-11-24 16:45] IADE TALEBI #9904 | musteri=Zeynep Demir | tutar=2850 TL | neden=cift cekim | onay=finans_onaylandi | iade_durumu=bekliyor`);
  }
  return parts.join('\n');
}

function buildSecurityArchive() {
  const parts = [];
  for (let i = 1; i <= 1900; i++) {
    parts.push(`[2026-11-27 ${String(i % 24).padStart(2, '0')}:${String(i % 60).padStart(2, '0')}:12] INFO svc=edge-gw-${(i % 6) + 1} req=${50000 + i} latency=${12 + (i % 9)}ms status=200 ok`);
    if (i === 510) parts.push(`[2026-11-27 09:10:04] ALERT svc=ssh-bastion src_ip=103.45.67.89 event=brute_force failed_attempts=847 target_user=root action_required=block_ip`);
    if (i === 1040) parts.push(`[2026-11-27 09:15:22] AUDIT svc=iam user=deploy-bot old_role=admin new_role=deployer reason=least_privilege_enforcement`);
    if (i === 1520) parts.push(`[2026-11-27 09:42:18] ALERT svc=api-key-vault leaked_key_id=key_live_9918a status=rotated_to_key_live_4402z affected_service=billing-worker`);
  }
  return parts.join('\n');
}

function buildBoardArchive() {
  const parts = [];
  for (let i = 1; i <= 1250; i++) {
    parts.push(`[Sprint-${(i % 36) + 1} Notu #${i}] Ekip guncellemesi: API gecikme izleme, rutin QA kosulari, dokumantasyon gozden gecirmesi tamamlandi.`);
    if (i === 310) parts.push(`[Yonetim Karari - Ekim] Lansman tarihi=15 Mayis | pazarlama_butcesi=40.000 TL | fiyatlandirma=29 USD/ay | urun_lideri=Mert`);
    if (i === 780) parts.push(`[Yonetim Karari - Kasim Revizyonu] Lansman tarihi 15 Mayis'tan 28 Mayis'a ertelendi | pazarlama_butcesi 65.000 TL'ye cikarildi | fiyatlandirma=39 USD/ay oldu | urun_lideri=Elif`);
    if (i === 1120) parts.push(`[Yatirimci Sunumu Hedefi] Seed turu hedefi=1.2M USD | kapanis_hedefi=Temmuz 2026 | odak_pazar=Avrupa ve ABD B2B AI ekipleri`);
  }
  return parts.join('\n');
}

function buildIncidentArchive() {
  const parts = [];
  for (let i = 1; i <= 1650; i++) {
    parts.push(`[2026-11-26 22:${String(i % 60).padStart(2, '0')}] worker-${(i % 12) + 1} queue_depth=${i % 40} cpu=${24 + (i % 15)}% mem=1.4GB heartbeat=ok`);
    if (i === 600) parts.push(`[2026-11-26 23:04:11] ERROR svc=checkout-api commit=a94f21c exception=TimeoutError db_pool_exhausted max_conn=20 p99_latency=14800ms`);
    if (i === 1180) parts.push(`[2026-11-26 23:19:40] HOTFIX commit=d71e88b author=Can change=db_pool_max_conn_increased_20_to_120 result=p99_dropped_to_140ms`);
    if (i === 1490) parts.push(`[2026-11-26 23:35:00] POSTMORTEM_ACTION_ITEM owner=infra-team deadline=2026-12-03 task=add_pgbouncer_and_circuit_breaker`);
  }
  return parts.join('\n');
}

const DATASETS = [
  {
    id: 'support',
    name: 'Kurumsal Destek',
    size: '205K CHAR',
    desc: 'E-posta, plan yükseltme ve iade çelişkileri.',
    domain: 'support',
    tools: ['update_email', 'refund_payment', 'upgrade_plan'],
    build: buildSupportArchive,
    questions: [
      'Ahmet Kaya’nın güncel e-postası, planı ve ücreti nedir?',
      'Zeynep Demir’in iade talebi tutarı ve durumu nedir?'
    ],
    preview: {
      raw_tokens: 58500,
      fold_tokens: 24,
      compression_ratio: 2437.5,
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
        fold: 'Ahmet Kaya’nın (#4821) güncel e-posta adresi ahmet@yeni.com, güncel planı Enterprise ve aylık ücreti 4.200 TL’dir. Eski e-posta ve Pro plan kayıtları düşürülmüştür.',
        decision: { route: 'local_action', tool: 'update_email', confidence: 0.96 }
      }
    }
  },
  {
    id: 'security',
    name: 'Güvenlik Logu',
    size: '220K CHAR',
    desc: 'SSH saldırgan IP, IAM düşürme ve sızan anahtar.',
    domain: 'security',
    tools: ['block_ip', 'revoke_key', 'audit_iam'],
    build: buildSecurityArchive,
    questions: [
      'Saldırgan IP adresi nedir ve ne yapılmalı?',
      'Sızan API anahtarı hangisi ve yeni anahtar nedir?'
    ]
  },
  {
    id: 'board',
    name: 'Yönetim Arşivi',
    size: '165K CHAR',
    desc: 'Değişen lansman tarihi, bütçe ve lider kararları.',
    domain: 'general',
    tools: ['update_roadmap', 'notify_team'],
    build: buildBoardArchive,
    questions: [
      'Güncel lansman tarihi, bütçe, fiyat ve lider kim?',
      'Seed yatırım hedefi ve odak pazar nedir?'
    ]
  },
  {
    id: 'incident',
    name: 'Incident Logu',
    size: '195K CHAR',
    desc: 'Kök neden, hotfix commit ve p99 düşüşü.',
    domain: 'coding',
    tools: ['rollback_deploy', 'open_incident'],
    build: buildIncidentArchive,
    questions: [
      'Kesintinin kök nedeni ve hotfix commit nedir?',
      'Postmortem aksiyon maddesi ve son tarihi nedir?'
    ]
  }
];

let activeDatasetId = 'support';
let tools = [];
let activeFacts = [];
let lastAdded = [];
let lastDropped = [];
let dropsFolded = false;
let sessionId = null;

function esc(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function fmtTok(n) {
  n = Number(n || 0);
  return n >= 1000 ? `${(n / 1000).toFixed(1)}K TOK` : `${Math.round(n)} TOK`;
}

function renderOchreGrid() {
  document.getElementById('ochreGrid').innerHTML = DATASETS.map(ds => `
    <button class="ds-col ${ds.id === activeDatasetId ? 'active' : ''}" onclick="loadDataset('${ds.id}', true)">
      <div class="ds-top">
        <span class="ds-name">${esc(ds.name)}</span>
        <span class="ds-size">${ds.size}</span>
      </div>
      <div class="ds-desc">${esc(ds.desc)}</div>
    </button>
  `).join('');
}

function renderQuestions(ds) {
  document.getElementById('qRow').innerHTML = (ds.questions || []).map((q, i) => `
    <button class="q-btn" onclick="pickQuestion(${i})">${esc(q)}</button>
  `).join('');
}

function pickQuestion(i) {
  const ds = DATASETS.find(x => x.id === activeDatasetId);
  if (!ds || !ds.questions[i]) return;
  document.getElementById('queryInput').value = ds.questions[i];
  runFold();
}

function renderTools() {
  document.getElementById('toolsGrid').innerHTML = tools.map((t, i) => `
    <div class="tool-badge ${t.enabled ? '' : 'off'}" onclick="toggleTool(${i})">
      <span>${esc(t.name)}</span>
      <button onclick="event.stopPropagation();removeTool(${i})">×</button>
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
  const len = document.getElementById('rawDataInput').value.length;
  document.getElementById('dataBadge').textContent = len >= 1000 ? `(${Math.round(len / 1000)}K)` : `(${len})`;
}

function handleFiles(files) {
  Array.from(files || []).forEach(f => {
    const r = new FileReader();
    r.onload = () => {
      const el = document.getElementById('rawDataInput');
      el.value = (el.value ? el.value + '\n\n' : '') + `[${f.name}]\n` + String(r.result || '');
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
    document.getElementById('p' + cap).classList.toggle('hidden', k !== name);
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
    if (r.kind === 'drop') return `<div class="diff-row is-drop ${dropsFolded ? 'folded' : ''}"><span class="diff-sign">−</span><span class="diff-t">${esc(r.text)}</span></div>`;
    if (r.kind === 'add') return `<div class="diff-row is-add"><span class="diff-sign">+</span><span class="diff-t">${esc(r.text)}</span></div>`;
    return `<div class="diff-row is-keep"><span class="diff-sign">·</span><span class="diff-t">${esc(r.text)}</span></div>`;
  }).join('');

  if (lastDropped.length > 0) {
    btn.style.display = 'inline-flex';
    btn.textContent = dropsFolded ? `${lastDropped.length} KATLANDI · AÇ` : `${lastDropped.length} DROP · KATLA`;
  } else {
    btn.style.display = 'none';
  }

  if (animateFold && lastDropped.length > 0) {
    dropsFolded = false;
    btn.style.display = 'inline-flex';
    btn.textContent = 'KATLANIYOR...';
    setTimeout(() => {
      dropsFolded = true;
      document.querySelectorAll('.diff-row.is-drop').forEach(el => el.classList.add('folded'));
      btn.textContent = `${lastDropped.length} KATLANDI · AÇ`;
    }, 650);
  }
}

function toggleDrops() {
  dropsFolded = !dropsFolded;
  document.querySelectorAll('.diff-row.is-drop').forEach(el => el.classList.toggle('folded', dropsFolded));
  document.getElementById('foldBtn').textContent = dropsFolded
    ? `${lastDropped.length} KATLANDI · AÇ`
    : `${lastDropped.length} DROP · KATLA`;
}

function addFact() {
  const inp = document.getElementById('manualFact');
  const v = inp.value.trim();
  if (!v) return;
  if (!activeFacts.includes(v)) { activeFacts.push(v); lastAdded.push(v); }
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
    added.forEach(a => { if (!activeFacts.some(f => f.toLowerCase() === a.toLowerCase())) activeFacts.push(a); });
  }

  const rawT = Number(data.raw_tokens || 1);
  const foldT = Number(data.fold_tokens || 1);
  const savePct = Math.max(0, (1 - foldT / Math.max(1, rawT)) * 100);
  const ratio = Number(data.compression_ratio || rawT / Math.max(1, foldT));

  document.getElementById('tokRaw').textContent = fmtTok(rawT);
  document.getElementById('tokFold').textContent = fmtTok(foldT);
  document.getElementById('tagSave').textContent = `−${savePct >= 99 ? savePct.toFixed(1) : Math.round(savePct)}%`;
  document.getElementById('tagRatio').textContent = `${ratio >= 10 ? Math.round(ratio) : ratio.toFixed(1)}×`;
  document.getElementById('tagAdd').textContent = `+${added.length} ADD`;
  document.getElementById('tagDrop').textContent = `−${dropped.length} DROP`;

  document.getElementById('foldText').textContent = out.fold || '—';
  const dec = out.decision || {};
  document.getElementById('mRoute').textContent = (dec.route || '—').toUpperCase();
  document.getElementById('mTool').textContent = (dec.tool || 'NO TOOL').toUpperCase();
  document.getElementById('mLatency').textContent = data.latency_ms != null ? `${Math.round(data.latency_ms)} MS` : 'HAZIR';
  document.getElementById('jsonPre').textContent = JSON.stringify(data, null, 2);

  dropsFolded = false;
  renderLedger(!isPreview && dropped.length > 0);
}

function loadDataset(id, autoRun = false) {
  const ds = DATASETS.find(x => x.id === id);
  if (!ds) return;
  activeDatasetId = id;
  document.getElementById('rawDataInput').value = ds.build();
  syncDataStats();
  tools = (ds.tools || []).map(name => ({ name, enabled: true }));
  renderTools();
  renderOchreGrid();
  renderQuestions(ds);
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
  const err = document.getElementById('errBox');
  err.classList.remove('show');
  const query = document.getElementById('queryInput').value.trim();
  const ctx = document.getElementById('rawDataInput').value.trim() || query;
  if (!query) return;

  const ds = DATASETS.find(x => x.id === activeDatasetId);
  const btn = document.getElementById('runBtn');
  btn.disabled = true;
  btn.innerHTML = '<span class="run-dot"></span>ÇALIŞIYOR...';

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
    btn.innerHTML = '<span class="run-dot"></span>ÇALIŞTIR';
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

async function loadHealth() {
  try {
    const h = await (await fetch('/health')).json();
    document.getElementById('healthMeta').textContent = `${h.model || 'AI'} · ${String(h.vram_mode || 'low').toUpperCase()} VRAM`;
  } catch (_) {
    document.getElementById('healthMeta').textContent = 'OFFLINE';
  }
}

loadHealth();
loadDataset('support', false);
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
