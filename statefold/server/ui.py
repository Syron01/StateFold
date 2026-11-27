"""StateFold Midnight Studio — RAG/Embed Data Store + Live Memory + Real AI Workbench."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>StateFold — Midnight AI Context &amp; Memory Studio</title>
<link href="https://fonts.cdnfonts.com/css/some-time-later" rel="stylesheet">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='10' fill='%2307090d'/%3E%3Cpath d='M7 11.5L16 7l9 4.5-9 4.5-9-4.5z' fill='%23f2f4f7'/%3E%3Cpath d='M7 16.5l9 4.5 9-4.5' fill='none' stroke='%2394a3b8' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3Cpath d='M7 21.5l9 4.5 9-4.5' fill='none' stroke='%23475569' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#06080b;
  --bg-deep:#090c10;
  --glass:rgba(255,255,255,0.042);
  --glass-strong:rgba(255,255,255,0.072);
  --glass-input:rgba(8,11,16,0.72);
  --border:rgba(255,255,255,0.095);
  --border-strong:rgba(255,255,255,0.18);
  --specular:inset 0 1px 0 rgba(255,255,255,0.11);
  --fg:#f2f4f7;
  --fg2:#9aa3b2;
  --fg3:#5f6978;
  --white:#f4f6f9;
  --white-ink:#07090c;
  --green:#34d399;
  --green-bg:rgba(52,211,153,0.10);
  --green-bd:rgba(52,211,153,0.26);
  --red:#f87171;
  --red-bg:rgba(248,113,113,0.10);
  --red-bd:rgba(248,113,113,0.26);
  --display:'Some Time Later',-apple-system,BlinkMacSystemFont,sans-serif;
  --sans:-apple-system,BlinkMacSystemFont,'Inter','Segoe UI',Roboto,sans-serif;
  --mono:'Cascadia Code','JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,monospace;
}

html,body{
  height:100%;
  background:var(--bg);
  color:var(--fg);
  font-family:var(--sans);
  font-size:13.5px;
  line-height:1.5;
  -webkit-font-smoothing:antialiased;
  font-variant-numeric:tabular-nums;
  overflow:hidden;
}
@media(max-width:1100px){html,body{overflow:auto}}

/* Midnight Obsidian Atmosphere */
body::before{
  content:"";
  position:fixed;
  inset:0;
  pointer-events:none;
  background:
    radial-gradient(ellipse 58% 44% at 84% -6%, rgba(210,224,242,0.10), transparent 70%),
    radial-gradient(ellipse 45% 40% at 10% 100%, rgba(120,138,162,0.06), transparent 72%),
    linear-gradient(180deg, #070a0e 0%, #05070a 100%);
  z-index:0;
}

button,input,textarea,select{font-family:inherit;color:inherit}
svg.ico{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0}

.app{
  position:relative;
  z-index:1;
  height:100vh;
  display:flex;
  flex-direction:column;
}
@media(max-width:1100px){.app{height:auto;min-height:100vh}}

/* Top Bar */
.topbar{
  height:56px;
  padding:0 20px;
  border-bottom:1px solid var(--border);
  background:rgba(6,8,11,0.72);
  backdrop-filter:blur(22px);
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:14px;
  flex-shrink:0;
}
.brand{display:flex;align-items:center;gap:11px;min-width:0}
.brand-title{
  font-family:var(--display);
  font-size:22px;
  letter-spacing:0.03em;
  color:var(--fg);
  line-height:1;
}
.pill-meta{
  height:26px;
  padding:0 11px;
  border-radius:9999px;
  background:var(--glass);
  border:1px solid var(--border);
  box-shadow:var(--specular);
  font-family:var(--mono);
  font-size:11px;
  color:var(--fg2);
  display:inline-flex;
  align-items:center;
  gap:6px;
  white-space:nowrap;
}
.topbar-right{display:flex;align-items:center;gap:8px;flex-shrink:0}

/* Midnight Smoked Pills */
.pill-btn{
  height:32px;
  padding:0 13px;
  border-radius:9999px;
  border:1px solid var(--border);
  background:var(--glass);
  backdrop-filter:blur(16px);
  box-shadow:var(--specular);
  color:var(--fg2);
  font-size:12px;
  font-weight:500;
  display:inline-flex;
  align-items:center;
  gap:6px;
  cursor:pointer;
  transition:background .15s,border-color .15s,color .15s,transform .12s;
}
.pill-btn:hover{background:var(--glass-strong);border-color:var(--border-strong);color:var(--fg)}
.pill-btn.active{background:rgba(255,255,255,0.13);border-color:rgba(255,255,255,0.28);color:var(--fg)}
.pill-btn.session-on{background:var(--green-bg);border-color:var(--green-bd);color:var(--green)}
.pill-sm{height:26px;padding:0 10px;font-size:11.5px}

/* Pure White Primary Play Capsule (Image 2 signature) */
.play-capsule{
  height:38px;
  padding:0 20px;
  border-radius:9999px;
  border:none;
  background:var(--white);
  color:var(--white-ink);
  font-family:var(--display);
  font-size:15px;
  letter-spacing:0.03em;
  display:inline-flex;
  align-items:center;
  gap:8px;
  cursor:pointer;
  box-shadow:0 0 26px rgba(255,255,255,0.16), 0 4px 14px rgba(0,0,0,0.45);
  transition:transform .12s,box-shadow .15s,opacity .15s;
}
.play-capsule:hover{transform:translateY(-1px);box-shadow:0 0 32px rgba(255,255,255,0.25), 0 6px 18px rgba(0,0,0,0.5)}
.play-capsule:active{transform:translateY(0)}
.play-capsule:disabled{opacity:.5;cursor:wait;transform:none}

/* 3-Column RAG / Workbench / Memory Grid */
.workspace{
  flex:1;
  min-height:0;
  display:grid;
  grid-template-columns:330px minmax(0,1fr) 320px;
  gap:0;
}
@media(max-width:1100px){.workspace{grid-template-columns:1fr}}

.col{
  display:flex;
  flex-direction:column;
  min-height:0;
  min-width:0;
  border-right:1px solid var(--border);
  background:rgba(7,10,14,0.42);
}
.col:last-child{border-right:none}
@media(max-width:1100px){.col{border-right:none;border-bottom:1px solid var(--border)}}

.col-head{
  padding:14px 16px 12px;
  border-bottom:1px solid var(--border);
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  flex-shrink:0;
}
.col-title{
  font-family:var(--display);
  font-size:16px;
  letter-spacing:0.03em;
  color:var(--fg);
  display:flex;
  align-items:center;
  gap:8px;
}
.col-body{
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:14px 16px;
  display:flex;
  flex-direction:column;
  gap:10px;
}
.col-body::-webkit-scrollbar{width:5px}
.col-body::-webkit-scrollbar-thumb{background:rgba(255,255,255,0.12);border-radius:99px}

/* RAG / Embed Source Cards */
.chunk-card{
  border-radius:16px;
  border:1px solid var(--border);
  background:var(--glass);
  backdrop-filter:blur(16px);
  box-shadow:var(--specular);
  padding:11px 12px;
  display:flex;
  flex-direction:column;
  gap:8px;
  transition:border-color .15s,opacity .15s;
}
.chunk-card:hover{border-color:var(--border-strong)}
.chunk-card.inactive{opacity:0.46}
.chunk-top{display:flex;align-items:center;justify-content:space-between;gap:8px}
.chunk-left{display:flex;align-items:center;gap:8px;min-width:0;flex:1}
.chunk-check{accent-color:var(--white);width:14px;height:14px;cursor:pointer;flex-shrink:0}
.chunk-name{
  background:transparent;
  border:none;
  color:var(--fg);
  font-size:12.5px;
  font-weight:600;
  outline:none;
  width:100%;
  min-width:0;
}
.chunk-tag{
  font-family:var(--mono);
  font-size:10px;
  color:var(--fg2);
  padding:2px 7px;
  border-radius:9999px;
  background:rgba(255,255,255,0.06);
  border:1px solid var(--border);
  flex-shrink:0;
}
.chunk-text{
  width:100%;
  min-height:68px;
  max-height:170px;
  padding:8px 10px;
  border-radius:11px;
  border:1px solid rgba(255,255,255,0.07);
  background:var(--glass-input);
  color:var(--fg);
  font-size:12px;
  line-height:1.5;
  resize:vertical;
  outline:none;
}
.chunk-text:focus{border-color:var(--border-strong)}
.chunk-foot{display:flex;align-items:center;justify-content:space-between;font-family:var(--mono);font-size:10.5px;color:var(--fg3)}
.icon-del{
  background:transparent;
  border:none;
  color:var(--fg3);
  cursor:pointer;
  padding:2px 4px;
  border-radius:6px;
}
.icon-del:hover{color:var(--red);background:var(--red-bg)}

.quick-add-row{
  padding:10px 14px;
  border-top:1px solid var(--border);
  display:flex;
  flex-wrap:wrap;
  gap:6px;
  flex-shrink:0;
}

/* Center Stage: Query + Tools + Output */
.center-col{background:rgba(5,7,10,0.28)}
.composer{
  padding:14px 18px;
  border-bottom:1px solid var(--border);
  display:flex;
  flex-direction:column;
  gap:10px;
  flex-shrink:0;
}
.query-bar{
  display:flex;
  align-items:center;
  gap:10px;
  padding:6px 8px 6px 16px;
  border-radius:9999px;
  border:1px solid var(--border-strong);
  background:var(--glass);
  backdrop-filter:blur(20px);
  box-shadow:var(--specular);
}
.query-input{
  flex:1;
  background:transparent;
  border:none;
  color:var(--fg);
  font-size:13.5px;
  outline:none;
  min-width:0;
}
.query-input::placeholder{color:var(--fg3)}

.tools-strip{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  flex-wrap:wrap;
}
.chip-list{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.chip{
  height:25px;
  padding:0 9px;
  border-radius:9999px;
  border:1px solid var(--border);
  background:var(--glass);
  color:var(--fg2);
  font-family:var(--mono);
  font-size:11px;
  display:inline-flex;
  align-items:center;
  gap:5px;
}
.chip button{background:none;border:none;color:var(--fg3);cursor:pointer;font-size:12px;line-height:1}
.chip button:hover{color:var(--red)}
.inline-add{
  height:25px;
  padding:0 10px;
  border-radius:9999px;
  border:1px dashed var(--border-strong);
  background:transparent;
  color:var(--fg2);
  font-size:11.5px;
  display:inline-flex;
  align-items:center;
  gap:4px;
  cursor:pointer;
}
.inline-add:hover{border-color:var(--fg);color:var(--fg);background:var(--glass)}
.mini-select{
  height:26px;
  padding:0 10px;
  border-radius:9999px;
  border:1px solid var(--border);
  background:var(--bg-deep);
  color:var(--fg2);
  font-size:11.5px;
  outline:none;
  cursor:pointer;
}

/* Output Cards */
.output-stage{
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:18px;
  display:flex;
  flex-direction:column;
  gap:14px;
}
.empty-hero{
  margin:auto;
  max-width:380px;
  text-align:center;
  display:flex;
  flex-direction:column;
  align-items:center;
  gap:10px;
}
.empty-hero h2{
  font-family:var(--display);
  font-size:24px;
  letter-spacing:0.03em;
  color:var(--fg);
}
.empty-hero p{font-size:13px;color:var(--fg2);line-height:1.55}

.glass-panel{
  border-radius:20px;
  border:1px solid var(--border);
  background:var(--glass);
  backdrop-filter:blur(20px);
  box-shadow:var(--specular);
  padding:14px 16px;
  display:flex;
  flex-direction:column;
  gap:10px;
}
.panel-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  flex-wrap:wrap;
}
.panel-label{
  font-family:var(--display);
  font-size:15px;
  letter-spacing:0.03em;
  color:var(--fg);
}
.route-badge{
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:600;
  padding:3px 10px;
  border-radius:9999px;
}
.route-big_llm{background:rgba(255,255,255,0.12);color:var(--fg);border:1px solid rgba(255,255,255,0.22)}
.route-local_action{background:var(--green-bg);color:var(--green);border:1px solid var(--green-bd)}
.route-abort{background:var(--red-bg);color:var(--red);border:1px solid var(--red-bd)}

.fold-answer{
  font-size:14.5px;
  line-height:1.65;
  color:var(--fg);
  white-space:pre-wrap;
  word-break:break-word;
}
.metrics-line{
  display:flex;
  align-items:center;
  gap:14px;
  font-family:var(--mono);
  font-size:11.5px;
  color:var(--fg2);
  flex-wrap:wrap;
}
.metrics-line b{color:var(--fg)}

.op-row{
  display:flex;
  align-items:flex-start;
  justify-content:space-between;
  gap:8px;
  padding:8px 11px;
  border-radius:12px;
  font-size:12.5px;
  line-height:1.45;
  word-break:break-word;
}
.op-row.add{background:var(--green-bg);border:1px solid var(--green-bd);color:#d1fae5}
.op-row.drop{background:var(--red-bg);border:1px solid var(--red-bd);color:#fee2e2}
.op-tag{font-family:var(--mono);font-size:10px;font-weight:700;flex-shrink:0;margin-top:2px}
.op-row.add .op-tag{color:var(--green)}
.op-row.drop .op-tag{color:var(--red)}

.json-box{
  padding:14px;
  border-radius:16px;
  border:1px solid var(--border);
  background:var(--glass-input);
  font-family:var(--mono);
  font-size:12px;
  line-height:1.55;
  color:var(--fg2);
  white-space:pre-wrap;
  word-break:break-word;
  overflow:auto;
}
.json-key{color:#93c5fd}
.json-str{color:#6ee7b7}
.json-num{color:#fcd34d}
.json-bool{color:#d8b4fe}
.json-null{color:#fca5a5}

/* Right Column: Memory & Turns */
.mem-add-row{
  display:flex;
  gap:6px;
}
.mem-input{
  flex:1;
  height:30px;
  padding:0 11px;
  border-radius:9999px;
  border:1px solid var(--border);
  background:var(--glass-input);
  color:var(--fg);
  font-size:12px;
  outline:none;
}
.mem-input:focus{border-color:var(--border-strong)}
.sub-label{
  display:flex;
  align-items:center;
  justify-content:space-between;
  font-size:11.5px;
  font-weight:600;
  color:var(--fg2);
  margin-top:4px;
}
.turn-card{
  padding:8px 11px;
  border-radius:12px;
  border:1px solid var(--border);
  background:var(--glass);
  display:flex;
  flex-direction:column;
  gap:4px;
  font-size:12px;
}
.err-box{
  display:none;
  padding:10px 14px;
  border-radius:12px;
  border:1px solid var(--red-bd);
  background:var(--red-bg);
  color:#fecaca;
  font-size:12.5px;
}
.err-box.show{display:block}
</style>
</head>
<body>
<div class="app">
  <!-- Top Bar -->
  <header class="topbar">
    <div class="brand">
      <svg width="24" height="24" viewBox="0 0 32 32" aria-hidden="true">
        <rect width="32" height="32" rx="10" fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.16)"/>
        <path d="M7 11.5L16 7l9 4.5-9 4.5-9-4.5z" fill="#f2f4f7"/>
        <path d="M7 16.5l9 4.5 9-4.5" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M7 21.5l9 4.5 9-4.5" fill="none" stroke="#475569" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
      <span class="brand-title">StateFold</span>
      <span class="pill-meta" id="healthMeta">AI · Low-VRAM</span>
    </div>
    <div class="topbar-right">
      <span class="pill-meta" id="ctxSummary">0 kaynak · 0 tok</span>
      <button class="pill-btn" id="sessionBtn" onclick="toggleSession()">
        <span id="sessionText">Yeni Oturum</span>
      </button>
      <button class="pill-btn pill-sm" onclick="toggleLang()" id="langBtn">TR</button>
    </div>
  </header>

  <!-- 3-Column RAG / Workbench / Memory Workspace -->
  <main class="workspace">
    <!-- LEFT: RAG / Embed Data Sources -->
    <section class="col">
      <div class="col-head">
        <span class="col-title">
          <svg class="ico" viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/><path d="M3 12c0 1.66 4 3 9 3s9-1.34 9-3"/></svg>
          <span data-tr="Veri &amp; Embedler" data-en="Data &amp; Chunks">Veri &amp; Embedler</span>
        </span>
        <div style="display:flex;gap:6px">
          <button class="pill-btn pill-sm" onclick="addChunk()">+ <span data-tr="Veri" data-en="Chunk">Veri</span></button>
          <button class="pill-btn pill-sm" onclick="document.getElementById('filePicker').click()">+ <span data-tr="Dosya" data-en="File">Dosya</span></button>
          <input type="file" id="filePicker" style="display:none" multiple accept=".txt,.md,.json,.log,.py,.js,.ts,.csv,.yaml,.yml" onchange="handleFileUpload(this.files)">
        </div>
      </div>

      <div class="col-body" id="chunkList"></div>

      <div class="quick-add-row">
        <button class="inline-add" onclick="addPreset('support')">+ Destek</button>
        <button class="inline-add" onclick="addPreset('contradiction')">+ Çelişki</button>
        <button class="inline-add" onclick="addPreset('security')">+ Güvenlik</button>
        <button class="inline-add" onclick="addPreset('stress')">+ 50K Log</button>
      </div>
    </section>

    <!-- CENTER: Query, Tools & Real AI Output -->
    <section class="col center-col">
      <div class="composer">
        <div class="query-bar">
          <input class="query-input" id="queryInput" type="text" placeholder="Herhangi bir soru veya komut yaz (yazdığın dilde gerçek AI yanıtlar)…">
          <button class="play-capsule" id="runBtn" onclick="runStateFold()">
            <svg class="ico" style="fill:currentColor;stroke:none;width:13px;height:13px" viewBox="0 0 24 24"><polygon points="6 3 20 12 6 21 6 3"/></svg>
            <span id="runLabel">Çalıştır</span>
          </button>
        </div>

        <div class="tools-strip">
          <div class="chip-list" id="toolChips"></div>
          <div style="display:flex;align-items:center;gap:6px">
            <select class="mini-select" id="domainSelect" aria-label="Domain">
              <option value="general">general</option>
              <option value="support">support</option>
              <option value="code">code</option>
              <option value="security">security</option>
              <option value="finance">finance</option>
              <option value="roleplay">roleplay</option>
              <option value="chat">chat</option>
              <option value="devops_infra">devops_infra</option>
              <option value="document">document</option>
            </select>
            <button class="pill-btn pill-sm active" id="viewPreviewBtn" onclick="setOutMode('preview')">Preview</button>
            <button class="pill-btn pill-sm" id="viewJsonBtn" onclick="setOutMode('json')">JSON</button>
          </div>
        </div>
        <div class="err-box" id="errorBox" role="alert"></div>
      </div>

      <div class="output-stage">
        <div class="empty-hero" id="emptyHero">
          <h2 data-tr="Verini Ekle, Sorunu Sor" data-en="Add Data, Ask Anything">Verini Ekle, Sorunu Sor</h2>
          <p data-tr="Soldaki veri/embed parçalarına istediğin metni veya dosyayı ekle, sağdaki hafızayı yönet. Gerçek AI modeli yazdığın dilde yanıtlar, çelişkileri çözer ve araç yönlendirmesi yapar." data-en="Add any text or file chunks on the left, manage live state memory on the right. The AI responds in your exact language, resolves contradictions, and routes tools.">Soldaki veri/embed parçalarına istediğin metni veya dosyayı ekle, sağdaki hafızayı yönet. Gerçek AI modeli yazdığın dilde yanıtlar, çelişkileri çözer ve araç yönlendirmesi yapar.</p>
        </div>

        <div id="resultWrap" style="display:none;flex-direction:column;gap:14px">
          <div class="glass-panel">
            <div class="panel-head">
              <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
                <span class="route-badge" id="routeBadge">-</span>
                <span style="font-family:var(--mono);font-size:12px;color:var(--fg2)" id="toolCallText"></span>
              </div>
              <div class="metrics-line">
                <span id="mLatency"><b>0s</b></span>
                <span id="mTokens">0 → 0 tok</span>
                <span id="mRatio"><b>1x</b></span>
                <span id="mConf">0%</span>
                <button class="pill-btn pill-sm" onclick="copyJson()" id="copyBtn">Kopyala</button>
              </div>
            </div>
            <div class="fold-answer" id="foldAnswer"></div>
          </div>

          <div class="glass-panel" id="deltaPanel">
            <div class="panel-head">
              <span class="panel-label" data-tr="Durum Değişimi (DROP / ADD)" data-en="State Delta (DROP / ADD)">Durum Değişimi (DROP / ADD)</span>
              <span class="pill-meta" id="deltaCount">0</span>
            </div>
            <div style="display:flex;flex-direction:column;gap:6px" id="deltaList"></div>
          </div>
        </div>

        <pre class="json-box" id="jsonBox" style="display:none"></pre>
      </div>
    </section>

    <!-- RIGHT: Live State Memory & Turn Timeline -->
    <section class="col">
      <div class="col-head">
        <span class="col-title">
          <svg class="ico" viewBox="0 0 24 24"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>
          <span data-tr="Canlı Hafıza" data-en="Live Memory">Canlı Hafıza</span>
        </span>
        <span class="pill-meta" id="memTotalBadge">0</span>
      </div>

      <div class="col-body">
        <div class="mem-add-row">
          <input class="mem-input" id="newFactInput" type="text" placeholder="+ Hafızaya kural/bilgi ekle…" onkeydown="if(event.key==='Enter')addManualFact()">
          <button class="pill-btn pill-sm" onclick="addManualFact()">+</button>
        </div>

        <div class="sub-label"><span data-tr="Aktif Hafıza (ADD)" data-en="Active Facts (ADD)">Aktif Hafıza (ADD)</span><span id="activeCount">0</span></div>
        <div style="display:flex;flex-direction:column;gap:6px" id="activeFactsList"></div>

        <div class="sub-label"><span data-tr="Düşürülenler (DROP)" data-en="Superseded (DROP)">Düşürülenler (DROP)</span><span id="droppedCount">0</span></div>
        <div style="display:flex;flex-direction:column;gap:6px" id="droppedFactsList"></div>

        <div class="sub-label"><span data-tr="Tur Geçmişi" data-en="Turns">Tur Geçmişi</span><span id="turnCount">0</span></div>
        <div style="display:flex;flex-direction:column;gap:6px" id="turnList"></div>
      </div>
    </section>
  </main>
</div>

<script>
let lang = 'tr';
let outMode = 'preview';
let sessionId = 'new';
let lastResult = null;
let activeFacts = [];
let droppedFacts = [];
let turns = [];
let tools = ['update_email', 'refund_payment'];

let chunks = [
  {
    id: uid(),
    title: 'Müşteri Konuşması #1',
    type: 'chat',
    enabled: true,
    content: '[09:12] Müşteri: Geçen ay faturamda 2 kez 149$ kesilmiş (#INV-8821).\n[09:14] Müşteri: Hesap e-postam artık ali@eskifirma.com değil, ali@yenifirma.com.'
  }
];

function uid() { return Math.random().toString(36).slice(2, 9); }

const PRESETS = {
  support: {
    title: 'Destek Kaydı',
    type: 'chat',
    content: '[09:00] Sistem: Kayıtlı e-posta ali@eskifirma.com\n[09:14] Müşteri: E-postamı değiştirdim, yeni adresim ali@yenifirma.com. #INV-8821 faturamda çift çekim (149$) var.',
    query: 'Müşterinin güncel e-postası ne ve hangi işlem yapılmalı?',
    domain: 'support',
    tools: ['update_email', 'refund_payment']
  },
  contradiction: {
    title: 'Doküman Çelişkisi',
    type: 'doc',
    content: 'README.md: Python >= 3.8 gerekli\npyproject.toml: requires-python = ">=3.11"\nCI pipeline: Python 3.11.7 kullanılıyor\nFAQ (eski): Minimum Python 3.8',
    query: 'Bu proje hangi Python versiyonunu gerektiriyor?',
    domain: 'code',
    tools: []
  },
  security: {
    title: 'Güvenlik Logu',
    type: 'log',
    content: '[ALERT] SSH brute-force: 847 failed attempts from 103.45.67.89\n[INFO] Last login: admin@192.168.1.5\n[WARN] User "deploy-bot" has stale API key (183 days)',
    query: 'Acil güvenlik aksiyonları neler?',
    domain: 'security',
    tools: ['block_ip', 'rotate_key']
  },
  stress: {
    title: '50K Sunucu Logu',
    type: 'log',
    content: (() => {
      const a = [];
      for (let i = 1; i <= 550; i++) a.push(`[08:${String(i%60).padStart(2,'0')}:00] [INFO] gateway heartbeat status=200 ok req_id=hb-${i}`);
      a.push('[09:05:00] IAM Policy v1: deploy-bot role=admin');
      a.push('[09:14:03] [ALERT] SSH brute-force: 847 attempts from 103.45.67.89');
      a.push('[09:15:20] Security Audit: deploy-bot downgraded to role=deployer');
      return a.join('\n');
    })(),
    query: 'Saldırgan IP ve deploy-bot güncel yetkisi nedir?',
    domain: 'security',
    tools: ['block_ip']
  }
};

function renderChunks() {
  const el = document.getElementById('chunkList');
  if (!chunks.length) {
    el.innerHTML = `<div style="text-align:center;color:var(--fg3);padding:28px 8px;font-size:12.5px">Henüz veri parçası yok. Yukarıdan <b>+ Veri</b> veya <b>+ Dosya</b> ekle.</div>`;
    updateCtxSummary();
    return;
  }
  el.innerHTML = chunks.map(c => {
    const tok = Math.max(0, Math.round(c.content.length / 3.4));
    return `
      <div class="chunk-card ${c.enabled ? '' : 'inactive'}">
        <div class="chunk-top">
          <div class="chunk-left">
            <input class="chunk-check" type="checkbox" ${c.enabled ? 'checked' : ''} onchange="toggleChunk('${c.id}', this.checked)">
            <input class="chunk-name" value="${esc(c.title)}" oninput="editChunkTitle('${c.id}', this.value)">
          </div>
          <span class="chunk-tag">${esc(c.type)}</span>
          <button class="icon-del" title="Sil" onclick="deleteChunk('${c.id}')">×</button>
        </div>
        <textarea class="chunk-text" oninput="editChunkBody('${c.id}', this.value)" placeholder="Metin, log, kod veya belge içeriği…">${esc(c.content)}</textarea>
        <div class="chunk-foot">
          <span>${c.content.length.toLocaleString()} chars · ~${tok.toLocaleString()} tok</span>
          <span>${c.enabled ? 'Aktif' : 'Pasif'}</span>
        </div>
      </div>`;
  }).join('');
  updateCtxSummary();
}

function addChunk(title = '', content = '', type = 'doc') {
  chunks.push({ id: uid(), title: title || `Veri Parçası #${chunks.length + 1}`, type, enabled: true, content });
  renderChunks();
}
function toggleChunk(id, checked) {
  const c = chunks.find(x => x.id === id);
  if (c) { c.enabled = checked; renderChunks(); }
}
function editChunkTitle(id, val) {
  const c = chunks.find(x => x.id === id);
  if (c) c.title = val;
}
function editChunkBody(id, val) {
  const c = chunks.find(x => x.id === id);
  if (c) { c.content = val; updateCtxSummary(); }
}
function deleteChunk(id) {
  chunks = chunks.filter(x => x.id !== id);
  renderChunks();
}

function addPreset(key) {
  const p = PRESETS[key];
  if (!p) return;
  addChunk(p.title, p.content, p.type);
  document.getElementById('queryInput').value = p.query;
  document.getElementById('domainSelect').value = p.domain;
  if (p.tools) { tools = [...p.tools]; renderTools(); }
}

function handleFileUpload(files) {
  Array.from(files || []).forEach(file => {
    const reader = new FileReader();
    reader.onload = () => addChunk(file.name, String(reader.result || ''), 'file');
    reader.readAsText(file);
  });
  document.getElementById('filePicker').value = '';
}

function updateCtxSummary() {
  const active = chunks.filter(c => c.enabled && c.content.trim());
  const chars = active.reduce((s, c) => s + c.content.length, 0);
  const tok = Math.round(chars / 3.4);
  document.getElementById('ctxSummary').textContent = `${active.length} kaynak · ~${tok.toLocaleString()} tok`;
}

function renderTools() {
  const el = document.getElementById('toolChips');
  el.innerHTML = tools.map((t, i) => `
    <span class="chip">${esc(t)}<button onclick="removeTool(${i})">×</button></span>
  `).join('') + `<button class="inline-add" onclick="promptAddTool()">+ Araç</button>`;
}
function removeTool(i) { tools.splice(i, 1); renderTools(); }
function promptAddTool() {
  const name = prompt('Araç adı (örn: send_slack, update_email, block_ip):');
  if (name && name.trim()) {
    tools.push(name.trim());
    renderTools();
  }
}

function addManualFact() {
  const inp = document.getElementById('newFactInput');
  const val = inp.value.trim();
  if (!val) return;
  if (!activeFacts.includes(val)) activeFacts.push(val);
  inp.value = '';
  renderMemory();
}
function removeFact(i) {
  activeFacts.splice(i, 1);
  renderMemory();
}

function renderMemory() {
  document.getElementById('activeCount').textContent = activeFacts.length;
  document.getElementById('droppedCount').textContent = droppedFacts.length;
  document.getElementById('turnCount').textContent = turns.length;
  document.getElementById('memTotalBadge').textContent = activeFacts.length;

  document.getElementById('activeFactsList').innerHTML = activeFacts.length
    ? activeFacts.map((f, i) => `<div class="op-row add"><div><span class="op-tag">ADD</span> ${esc(f)}</div><button class="icon-del" onclick="removeFact(${i})">×</button></div>`).join('')
    : '<div style="font-size:12px;color:var(--fg3)">Henüz aktif hafıza yok.</div>';

  document.getElementById('droppedFactsList').innerHTML = droppedFacts.length
    ? droppedFacts.map(f => `<div class="op-row drop"><div><span class="op-tag">DROP</span> <span style="text-decoration:line-through;opacity:.75">${esc(f)}</span></div></div>`).join('')
    : '<div style="font-size:12px;color:var(--fg3)">—</div>';

  document.getElementById('turnList').innerHTML = turns.length
    ? turns.slice().reverse().map((t, idx) => `
      <div class="turn-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px">
          <span class="route-badge route-${t.route}" style="font-size:10px;padding:1px 7px">${t.route}</span>
          <span style="font-family:var(--mono);font-size:10.5px;color:var(--fg3)">${(t.latency_ms/1000).toFixed(2)}s · ${t.ratio}x</span>
        </div>
        <div style="color:var(--fg)">${esc(t.query)}</div>
      </div>`).join('')
    : '<div style="font-size:12px;color:var(--fg3)">—</div>';
}

function toggleSession() {
  if (sessionId && sessionId !== 'new') {
    fetch('/v1/sessions/' + sessionId, {method:'DELETE'}).catch(()=>{});
    sessionId = 'new';
    activeFacts = [];
    droppedFacts = [];
    turns = [];
  } else {
    sessionId = sessionId ? null : 'new';
  }
  updateSessionUI();
  renderMemory();
}

function updateSessionUI() {
  const btn = document.getElementById('sessionBtn');
  const txt = document.getElementById('sessionText');
  btn.classList.toggle('session-on', Boolean(sessionId));
  if (sessionId && sessionId !== 'new') txt.textContent = `Oturum Aktif (T${turns.length}) · Sıfırla`;
  else if (sessionId === 'new') txt.textContent = 'Oturum Açık';
  else txt.textContent = 'Oturum Kapalı';
}

function setOutMode(m) {
  outMode = m;
  document.getElementById('viewPreviewBtn').classList.toggle('active', m === 'preview');
  document.getElementById('viewJsonBtn').classList.toggle('active', m === 'json');
  if (!lastResult) return;
  document.getElementById('resultWrap').style.display = m === 'preview' ? 'flex' : 'none';
  document.getElementById('jsonBox').style.display = m === 'json' ? 'block' : 'none';
}

function showError(msg) {
  const el = document.getElementById('errorBox');
  el.textContent = msg || '';
  el.classList.toggle('show', Boolean(msg));
}

async function runStateFold() {
  showError('');
  const activeChunks = chunks.filter(c => c.enabled && c.content.trim());
  const rawContext = activeChunks.map(c => `[SOURCE: ${c.title}]\n${c.content.trim()}`).join('\n\n');
  const query = document.getElementById('queryInput').value.trim();

  if (!query) { showError('Lütfen bir soru veya komut yaz.'); return; }
  const ctxToSend = rawContext || query;

  const btn = document.getElementById('runBtn');
  const lbl = document.getElementById('runLabel');
  btn.disabled = true;
  lbl.textContent = 'Düşünüyor…';

  try {
    const resp = await fetch('/v1/statefold', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
        raw_context: ctxToSend,
        query,
        domain: document.getElementById('domainSelect').value,
        tools,
        current_state: activeFacts,
        session_id: sessionId
      })
    });
    if (!resp.ok) throw new Error(await resp.text());
    const data = await resp.json();
    lastResult = data;

    if (data.session_id) {
      sessionId = data.session_id;
      if (data.active_facts) activeFacts = data.active_facts;
      if (data.dropped_facts) droppedFacts = data.dropped_facts;
    } else if (data.output && data.output.state) {
      data.output.state.forEach(op => {
        if (op.op === 'ADD' && !activeFacts.includes(op.fact)) activeFacts.push(op.fact);
        if (op.op === 'DROP' && !droppedFacts.includes(op.fact)) droppedFacts.push(op.fact);
      });
    }

    turns.push({ query, route: data.output.decision.route, latency_ms: data.latency_ms, ratio: data.compression_ratio });
    renderResult(data);
    updateSessionUI();
    renderMemory();
  } catch (e) {
    showError('Hata: ' + (e.message || e));
  } finally {
    btn.disabled = false;
    lbl.textContent = lang === 'tr' ? 'Çalıştır' : 'Run';
  }
}

function renderResult(data) {
  document.getElementById('emptyHero').style.display = 'none';
  setOutMode(outMode);

  const out = data.output;
  const dec = out.decision;

  const rb = document.getElementById('routeBadge');
  rb.textContent = dec.route;
  rb.className = 'route-badge route-' + dec.route;

  document.getElementById('toolCallText').textContent = dec.tool
    ? `${dec.tool}(${JSON.stringify(dec.args || {})})`
    : '';
  document.getElementById('mLatency').innerHTML = `<b>${(data.latency_ms/1000).toFixed(2)}s</b>`;
  document.getElementById('mTokens').textContent = `${data.raw_tokens.toLocaleString()} → ${data.fold_tokens.toLocaleString()} tok`;
  document.getElementById('mRatio').innerHTML = `<b>${data.compression_ratio}x</b>`;
  document.getElementById('mConf').textContent = `${Math.round(dec.confidence * 100)}%`;

  document.getElementById('foldAnswer').textContent = out.fold;
  document.getElementById('deltaCount').textContent = out.state.length;
  document.getElementById('deltaPanel').style.display = out.state.length ? 'flex' : 'none';
  document.getElementById('deltaList').innerHTML = out.state.map(op =>
    `<div class="op-row ${op.op.toLowerCase()}"><div><span class="op-tag">${op.op}</span> ${esc(op.fact)}</div></div>`
  ).join('');

  document.getElementById('jsonBox').innerHTML = syntaxHighlight(JSON.stringify(data, null, 2));
}

function copyJson() {
  if (!lastResult) return;
  navigator.clipboard.writeText(JSON.stringify(lastResult, null, 2));
  const b = document.getElementById('copyBtn');
  b.textContent = 'Kopyalandı';
  setTimeout(() => b.textContent = 'Kopyala', 1200);
}

function toggleLang() {
  lang = lang === 'tr' ? 'en' : 'tr';
  document.getElementById('langBtn').textContent = lang.toUpperCase();
  document.querySelectorAll('[data-tr]').forEach(el => {
    el.textContent = el.getAttribute('data-' + lang) || el.textContent;
  });
  document.getElementById('runLabel').textContent = lang === 'tr' ? 'Çalıştır' : 'Run';
}

function esc(s) {
  const d = document.createElement('div');
  d.textContent = String(s ?? '');
  return d.innerHTML;
}

function syntaxHighlight(json) {
  return json.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')
    .replace(/"([^"]+)"(?=\s*:)/g,'<span class="json-key">"$1"</span>')
    .replace(/:\s*"([^"]*)"/g,': <span class="json-str">"$1"</span>')
    .replace(/:\s*(\d+\.?\d*)/g,': <span class="json-num">$1</span>')
    .replace(/:\s*(true|false)/g,': <span class="json-bool">$1</span>')
    .replace(/:\s*(null)/g,': <span class="json-null">$1</span>');
}

document.addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
    e.preventDefault();
    runStateFold();
  }
});

fetch('/health').then(r => r.json()).then(h => {
  document.getElementById('healthMeta').textContent = `AI · ${h.vram_mode}-VRAM`;
}).catch(()=>{});

document.getElementById('queryInput').value = 'E-postayı güncelle ve çift ücret iadesini yönlendir.';
renderChunks();
renderTools();
updateSessionUI();
renderMemory();
</script>
</body>
</html>"""
