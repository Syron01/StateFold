"""StateFold UI — Git-diff State Ledger & Token Compression Workspace."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr" data-theme="paper">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StateFold — Durum Defteri</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='5' fill='%231C1B18'/%3E%3Cpath d='M8 11h16M8 16h11M8 21h7' stroke='%23F5F2EB' stroke-width='2.2' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}

/* Warm Paper Cream (default) */
:root,
[data-theme="paper"]{
  --bg:#F5F2EB;
  --surface:#FCFBF8;
  --surface-2:#EFECE3;
  --border:#DDD7C9;
  --border-strong:#C2BAAC;
  --ink:#1C1B18;
  --ink-2:#57534B;
  --ink-3:#857F74;
  --btn-bg:#1C1B18;
  --btn-fg:#FCFBF8;
  --btn-hover:#312F2A;

  /* Semantic ONLY: ADD / DROP diff states */
  --add-bg:#EBF5EE;
  --add-border:#B7DFC2;
  --add-ink:#196235;
  --drop-bg:#FAECEC;
  --drop-border:#E8BABA;
  --drop-ink:#9E2A2B;

  --bar-raw:#DDD7C9;
  --bar-folded:#1C1B18;

  --r:5px;
  --r-sm:4px;
  --sans:'IBM Plex Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,SFMono-Regular,Consolas,monospace;
}

/* Warm Charcoal (optional dark mode — never pure #000) */
[data-theme="charcoal"]{
  --bg:#171614;
  --surface:#1E1D1A;
  --surface-2:#262420;
  --border:#33302B;
  --border-strong:#4A463E;
  --ink:#ECE8DF;
  --ink-2:#A69F93;
  --ink-3:#756F65;
  --btn-bg:#ECE8DF;
  --btn-fg:#171614;
  --btn-hover:#D8D2C5;

  --add-bg:rgba(38,132,72,0.16);
  --add-border:rgba(68,176,108,0.34);
  --add-ink:#6DD394;
  --drop-bg:rgba(196,65,67,0.16);
  --drop-border:rgba(220,96,98,0.34);
  --drop-ink:#F08C8D;

  --bar-raw:#33302B;
  --bar-folded:#ECE8DF;
}

html,body{
  height:100%;
  background:var(--bg);
  color:var(--ink);
  font-family:var(--sans);
  font-size:13.5px;
  line-height:1.5;
  -webkit-font-smoothing:antialiased;
}

.app{
  min-height:100vh;
  display:flex;
  flex-direction:column;
}

/* Top Bar */
.topbar{
  height:48px;
  padding:0 18px;
  border-bottom:1px solid var(--border);
  background:var(--surface);
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:16px;
  position:sticky;
  top:0;
  z-index:30;
}
.brand{
  display:flex;
  align-items:center;
  gap:9px;
  font-weight:600;
  font-size:14.5px;
  letter-spacing:-0.015em;
}
.brand-mark{
  width:22px;
  height:22px;
  border-radius:var(--r-sm);
  background:var(--ink);
  color:var(--surface);
  display:grid;
  place-items:center;
}
.brand-sub{
  font-size:12px;
  font-weight:400;
  color:var(--ink-3);
  border-left:1px solid var(--border);
  padding-left:10px;
}
.top-right{
  display:flex;
  align-items:center;
  gap:8px;
}
.meta-inline{
  font-family:var(--mono);
  font-size:11.5px;
  color:var(--ink-2);
  padding-right:6px;
}

/* Buttons — sharp 4-5px corners, hairline borders, no pills */
.btn{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:6px;
  height:30px;
  padding:0 10px;
  border-radius:var(--r-sm);
  border:1px solid var(--border);
  background:var(--surface);
  color:var(--ink);
  font-family:var(--sans);
  font-size:12.5px;
  font-weight:500;
  cursor:pointer;
  transition:background .12s,border-color .12s;
  white-space:nowrap;
}
.btn:hover{background:var(--surface-2);border-color:var(--border-strong)}
.btn:disabled{opacity:.48;cursor:not-allowed}
.btn-primary{
  background:var(--btn-bg);
  color:var(--btn-fg);
  border-color:var(--btn-bg);
  padding:0 16px;
  height:36px;
  font-size:13px;
}
.btn-primary:hover:not(:disabled){background:var(--btn-hover);border-color:var(--btn-hover)}
.btn-ghost{
  border-color:transparent;
  background:transparent;
  color:var(--ink-2);
}
.btn-ghost:hover{background:var(--surface-2);color:var(--ink);border-color:transparent}
.btn-xs{
  height:25px;
  padding:0 8px;
  font-size:11.5px;
}

.seg{
  display:inline-flex;
  border:1px solid var(--border);
  border-radius:var(--r-sm);
  overflow:hidden;
  background:var(--surface-2);
}
.seg button{
  height:28px;
  padding:0 10px;
  border:none;
  background:transparent;
  color:var(--ink-2);
  font-family:var(--sans);
  font-size:12px;
  font-weight:500;
  cursor:pointer;
}
.seg button.active{
  background:var(--surface);
  color:var(--ink);
}

/* Main Asymmetric Two-Pane Layout */
.layout{
  flex:1;
  display:grid;
  grid-template-columns:320px minmax(0,1fr);
  min-height:calc(100vh - 48px);
}

/* Left Rail: Data Sources + Flat Tools List */
.rail{
  border-right:1px solid var(--border);
  background:var(--surface);
  display:flex;
  flex-direction:column;
  min-height:0;
}
.rail-section{
  padding:14px 16px;
  border-bottom:1px solid var(--border);
}
.rail-section.grow{
  flex:1;
  display:flex;
  flex-direction:column;
  min-height:240px;
  border-bottom:1px solid var(--border);
}
.sec-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  margin-bottom:10px;
}
.sec-title{
  font-size:12px;
  font-weight:600;
  color:var(--ink);
  letter-spacing:-0.01em;
}
.sec-meta{
  font-family:var(--mono);
  font-size:11px;
  color:var(--ink-3);
}
.sec-actions{
  display:flex;
  gap:6px;
}

.source-list{
  display:flex;
  flex-direction:column;
  gap:8px;
  overflow-y:auto;
  max-height:46vh;
  padding-right:2px;
}
.source-item{
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--bg);
  overflow:hidden;
}
.source-item.off{opacity:.52}
.source-top{
  display:flex;
  align-items:center;
  gap:8px;
  padding:7px 9px;
  border-bottom:1px solid var(--border);
  background:var(--surface-2);
}
.source-top input[type="checkbox"]{
  accent-color:var(--ink);
  cursor:pointer;
}
.source-title{
  flex:1;
  min-width:0;
  border:none;
  background:transparent;
  color:var(--ink);
  font-family:var(--sans);
  font-size:12px;
  font-weight:500;
  outline:none;
}
.source-tok{
  font-family:var(--mono);
  font-size:10.5px;
  color:var(--ink-3);
}
.icon-x{
  border:none;
  background:transparent;
  color:var(--ink-3);
  cursor:pointer;
  font-size:14px;
  line-height:1;
  padding:0 3px;
}
.icon-x:hover{color:var(--ink)}
.source-body{
  width:100%;
  min-height:76px;
  max-height:160px;
  resize:vertical;
  border:none;
  background:transparent;
  color:var(--ink);
  font-family:var(--sans);
  font-size:12.5px;
  line-height:1.45;
  padding:8px 9px;
  outline:none;
}

/* Flat Tools List (NO pill badges) */
.tool-list{
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--bg);
  overflow:hidden;
}
.tool-row{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  padding:6px 9px;
  border-bottom:1px solid var(--border);
  font-size:12px;
}
.tool-row:last-child{border-bottom:none}
.tool-left{
  display:flex;
  align-items:center;
  gap:8px;
  min-width:0;
}
.tool-left input[type="checkbox"]{
  accent-color:var(--ink);
  cursor:pointer;
}
.tool-name{
  font-family:var(--mono);
  font-size:12px;
  color:var(--ink);
  overflow:hidden;
  text-overflow:ellipsis;
}
.tool-row.off .tool-name{color:var(--ink-3);text-decoration:line-through}
.tool-add{
  display:flex;
  gap:6px;
  margin-top:8px;
}
.input{
  flex:1;
  height:30px;
  padding:0 9px;
  border:1px solid var(--border);
  border-radius:var(--r-sm);
  background:var(--bg);
  color:var(--ink);
  font-family:var(--sans);
  font-size:12.5px;
  outline:none;
}
.input:focus{border-color:var(--border-strong);background:var(--surface)}
.input-mono{font-family:var(--mono);font-size:12px}

/* Center Stage: Ledger-First Product Workspace */
.stage{
  padding:22px 28px 36px;
  max-width:940px;
  width:100%;
  margin:0 auto;
  display:flex;
  flex-direction:column;
  gap:18px;
}

/* 1. Concrete Delta Summary + Before/After Token Bar */
.summary-card{
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--surface);
  padding:16px 18px;
  display:flex;
  flex-direction:column;
  gap:12px;
}
.summary-top{
  display:flex;
  align-items:baseline;
  justify-content:space-between;
  gap:12px;
  flex-wrap:wrap;
}
.delta-headline{
  font-size:17px;
  font-weight:600;
  letter-spacing:-0.02em;
  color:var(--ink);
}
.delta-sub{
  font-family:var(--mono);
  font-size:11.5px;
  color:var(--ink-2);
}

/* Before -> After Token Bar */
.token-bar-wrap{
  display:flex;
  flex-direction:column;
  gap:6px;
}
.token-bar-numbers{
  display:flex;
  align-items:baseline;
  justify-content:space-between;
  gap:10px;
  font-family:var(--mono);
  font-size:13px;
}
.tok-arrow{
  display:flex;
  align-items:baseline;
  gap:8px;
}
.tok-before{color:var(--ink-2)}
.tok-sep{color:var(--ink-3)}
.tok-after{color:var(--ink);font-weight:600}
.tok-saved{
  font-family:var(--mono);
  font-size:12px;
  font-weight:600;
  color:var(--add-ink);
}
.token-track{
  height:8px;
  width:100%;
  border-radius:3px;
  background:var(--bar-raw);
  overflow:hidden;
  position:relative;
}
.token-fill{
  height:100%;
  background:var(--bar-folded);
  border-radius:3px;
  transition:width .55s cubic-bezier(.22,1,.36,1);
}

/* 2. Query Bar (Composer) */
.composer{
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--surface);
  padding:10px 12px;
  display:flex;
  align-items:center;
  gap:10px;
}
.composer input{
  flex:1;
  border:none;
  background:transparent;
  color:var(--ink);
  font-family:var(--sans);
  font-size:14px;
  outline:none;
  min-width:0;
}
.composer input::placeholder{color:var(--ink-3)}
.select{
  height:32px;
  padding:0 8px;
  border:1px solid var(--border);
  border-radius:var(--r-sm);
  background:var(--bg);
  color:var(--ink);
  font-family:var(--sans);
  font-size:12px;
  outline:none;
  cursor:pointer;
}

/* Error Notice */
.error-bar{
  display:none;
  padding:10px 12px;
  border:1px solid var(--drop-border);
  background:var(--drop-bg);
  color:var(--drop-ink);
  border-radius:var(--r);
  font-size:12.5px;
}
.error-bar.show{display:block}

/* 3. Git-Diff State Ledger (The Core Product) */
.ledger{
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--surface);
  overflow:hidden;
}
.ledger-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  padding:10px 14px;
  border-bottom:1px solid var(--border);
  background:var(--surface-2);
}
.ledger-title{
  font-size:12.5px;
  font-weight:600;
  color:var(--ink);
}
.ledger-counts{
  display:flex;
  align-items:center;
  gap:12px;
  font-family:var(--mono);
  font-size:11.5px;
}
.cnt-add{color:var(--add-ink);font-weight:500}
.cnt-drop{color:var(--drop-ink);font-weight:500}
.cnt-keep{color:var(--ink-2)}

.diff-body{
  display:flex;
  flex-direction:column;
}
.diff-row{
  display:grid;
  grid-template-columns:30px minmax(0,1fr) auto;
  align-items:baseline;
  gap:8px;
  padding:8px 14px;
  border-bottom:1px solid var(--border);
  font-size:13px;
  transition:max-height .42s cubic-bezier(.22,1,.36,1),
             opacity .32s ease,
             padding .38s cubic-bezier(.22,1,.36,1),
             transform .38s cubic-bezier(.22,1,.36,1);
  max-height:120px;
  overflow:hidden;
  transform-origin:top center;
}
.diff-row:last-child{border-bottom:none}
.diff-sign{
  font-family:var(--mono);
  font-weight:600;
  font-size:13px;
  user-select:none;
}
.diff-text{word-break:break-word}
.diff-tag{
  font-family:var(--mono);
  font-size:10.5px;
  color:var(--ink-3);
}

/* ADD line */
.diff-row.is-add{
  background:var(--add-bg);
  color:var(--add-ink);
}
.diff-row.is-add .diff-tag{color:var(--add-ink);opacity:.8}

/* DROP line + Fold animation */
.diff-row.is-drop{
  background:var(--drop-bg);
  color:var(--drop-ink);
}
.diff-row.is-drop .diff-text{
  text-decoration:line-through;
  text-decoration-thickness:1.5px;
}
.diff-row.is-drop .diff-tag{color:var(--drop-ink);opacity:.8}

.diff-row.is-drop.folded{
  max-height:0;
  opacity:0;
  padding-top:0;
  padding-bottom:0;
  border-bottom-color:transparent;
  transform:scaleY(0.75);
}

/* Active (carried over) line */
.diff-row.is-keep{
  background:var(--surface);
  color:var(--ink);
}
.diff-row.is-keep .diff-sign{color:var(--ink-3)}

/* Fold handle bar for collapsed DROP lines */
.fold-handle{
  display:none;
  width:100%;
  text-align:left;
  padding:7px 14px;
  border:none;
  border-bottom:1px solid var(--border);
  background:var(--surface-2);
  color:var(--ink-2);
  font-family:var(--mono);
  font-size:11.5px;
  cursor:pointer;
}
.fold-handle:hover{color:var(--ink)}
.fold-handle.show{display:flex;align-items:center;justify-content:space-between}

/* Inline Manual Memory Add inside Ledger */
.ledger-foot{
  display:flex;
  gap:8px;
  padding:9px 14px;
  border-top:1px solid var(--border);
  background:var(--bg);
}

/* 4. Folded Answer & Routing Metadata */
.answer-card{
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--surface);
  overflow:hidden;
}
.answer-body{
  padding:15px 18px;
  font-size:14px;
  line-height:1.6;
  color:var(--ink);
  white-space:pre-wrap;
}
.answer-meta{
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  border-top:1px solid var(--border);
  background:var(--surface-2);
}
.meta-cell{
  padding:8px 12px;
  border-right:1px solid var(--border);
  display:flex;
  flex-direction:column;
  gap:2px;
}
.meta-cell:last-child{border-right:none}
.meta-k{font-size:11px;color:var(--ink-3)}
.meta-v{font-family:var(--mono);font-size:12px;color:var(--ink);font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

/* JSON Drawer */
.json-box{
  display:none;
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--surface);
  overflow:hidden;
}
.json-box.show{display:block}
.json-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  padding:8px 14px;
  border-bottom:1px solid var(--border);
  background:var(--surface-2);
  font-family:var(--mono);
  font-size:11.5px;
  color:var(--ink-2);
}
.json-pre{
  padding:14px;
  font-family:var(--mono);
  font-size:12px;
  line-height:1.5;
  overflow:auto;
  max-height:380px;
  color:var(--ink);
}

/* 5. Substantial Onboarding Scenario Cards */
.scenarios-section{
  display:flex;
  flex-direction:column;
  gap:10px;
  margin-top:4px;
}
.scenarios-head{
  display:flex;
  align-items:baseline;
  justify-content:space-between;
}
.scenarios-grid{
  display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));
  gap:10px;
}
.sc-card{
  text-align:left;
  padding:13px 14px;
  border:1px solid var(--border);
  border-radius:var(--r);
  background:var(--surface);
  color:var(--ink);
  cursor:pointer;
  display:flex;
  flex-direction:column;
  gap:5px;
  transition:border-color .12s,background .12s;
}
.sc-card:hover{
  border-color:var(--border-strong);
  background:var(--surface-2);
}
.sc-card.active{
  border-color:var(--ink);
}
.sc-top{
  display:flex;
  align-items:baseline;
  justify-content:space-between;
  gap:8px;
}
.sc-name{
  font-size:13px;
  font-weight:600;
  color:var(--ink);
}
.sc-stat{
  font-family:var(--mono);
  font-size:11px;
  color:var(--ink-3);
}
.sc-desc{
  font-size:12px;
  color:var(--ink-2);
  line-height:1.45;
}

/* Loading pulse */
.running .delta-headline::after{
  content:' ...';
  font-family:var(--mono);
}

@media (max-width:960px){
  .layout{grid-template-columns:1fr}
  .rail{border-right:none;border-bottom:1px solid var(--border)}
  .stage{padding:16px}
  .answer-meta{grid-template-columns:repeat(2,minmax(0,1fr))}
  .scenarios-grid{grid-template-columns:1fr}
}
</style>
</head>
<body>
<div class="app" id="appRoot">
  <!-- Top Bar -->
  <header class="topbar">
    <div class="brand">
      <div class="brand-mark" aria-hidden="true">
        <svg width="13" height="13" viewBox="0 0 16 16" fill="none">
          <path d="M2 4h12M2 8h8.5M2 12h5.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>
        </svg>
      </div>
      <span>StateFold</span>
      <span class="brand-sub">Durum Defteri &amp; Bağlam Sıkıştırma</span>
    </div>
    <div class="top-right">
      <span class="meta-inline" id="healthMeta">bağlanıyor...</span>
      <div class="seg" role="tablist">
        <button id="tabLedger" class="active" onclick="setView('ledger')">Defter</button>
        <button id="tabJson" onclick="setView('json')">JSON</button>
      </div>
      <button class="btn" onclick="resetSession()">Yeni Oturum</button>
      <button class="btn" id="themeBtn" onclick="toggleTheme()">Koyu Gri</button>
    </div>
  </header>

  <div class="layout">
    <!-- Left Rail: Veri Kaynakları + Düz Araç Listesi -->
    <aside class="rail">
      <div class="rail-section grow">
        <div class="sec-head">
          <div>
            <div class="sec-title">Veri Kaynakları</div>
            <div class="sec-meta" id="sourceStats">0 parça · 0 tok</div>
          </div>
          <div class="sec-actions">
            <button class="btn btn-xs" onclick="addSource()">+ Metin</button>
            <button class="btn btn-xs" onclick="document.getElementById('fileInput').click()">+ Dosya</button>
            <input type="file" id="fileInput" hidden multiple accept=".txt,.md,.json,.log,.py,.js,.ts,.csv,.yaml,.yml" onchange="handleFiles(this.files)">
          </div>
        </div>
        <div class="source-list" id="sourceList"></div>
      </div>

      <div class="rail-section">
        <div class="sec-head">
          <div class="sec-title">Araçlar</div>
          <div class="sec-meta" id="toolCount">0 aktif</div>
        </div>
        <div class="tool-list" id="toolList"></div>
        <div class="tool-add">
          <input id="newToolInput" class="input input-mono" placeholder="yeni_arac_adi" onkeydown="if(event.key==='Enter')addTool()">
          <button class="btn" onclick="addTool()">Ekle</button>
        </div>
      </div>
    </aside>

    <!-- Center Stage -->
    <main class="stage">
      <!-- 1. Concrete Delta Summary & Before/After Token Bar -->
      <section class="summary-card">
        <div class="summary-top">
          <div class="delta-headline" id="deltaHeadline">3 satır eklendi, 1 çelişki düşürüldü, −73% token</div>
          <div class="delta-sub" id="sessionSub">örnek durum · canlı çalıştırmak için Çalıştır'a basın</div>
        </div>
        <div class="token-bar-wrap">
          <div class="token-bar-numbers">
            <div class="tok-arrow">
              <span class="tok-before" id="tokBefore">44 tok</span>
              <span class="tok-sep">→</span>
              <span class="tok-after" id="tokAfter">12 tok</span>
            </div>
            <span class="tok-saved" id="tokSaved">−73% · 3.7× sıkıştırma</span>
          </div>
          <div class="token-track" aria-label="Token sıkıştırma oranı">
            <div class="token-fill" id="tokenFill" style="width:27%"></div>
          </div>
        </div>
      </section>

      <!-- 2. Query Composer -->
      <section class="composer">
        <input id="queryInput" placeholder="Bağlamla ilgili herhangi bir soru veya komut yazın..." onkeydown="if((event.ctrlKey||event.metaKey)&&event.key==='Enter')runFold()">
        <select id="domainSelect" class="select" aria-label="Alan">
          <option value="general">Genel</option>
          <option value="support">Destek</option>
          <option value="security">Güvenlik</option>
          <option value="coding">Kod</option>
        </select>
        <button class="btn btn-primary" id="runBtn" onclick="runFold()">Çalıştır</button>
      </section>

      <div class="error-bar" id="errorBar"></div>

      <!-- 3. Git-Diff State Ledger -->
      <section class="ledger" id="ledgerView">
        <div class="ledger-head">
          <div class="ledger-title">Durum Defteri (Git Diff)</div>
          <div class="ledger-counts">
            <span class="cnt-add" id="cntAdd">+3 eklenen</span>
            <span class="cnt-drop" id="cntDrop">−1 düşürülen</span>
            <span class="cnt-keep" id="cntKeep">3 aktif satır</span>
          </div>
        </div>

        <button class="fold-handle" id="foldHandle" onclick="toggleFoldedDrops()">
          <span id="foldHandleLabel">1 düşürülen satır katlandı</span>
          <span id="foldHandleAction">göster</span>
        </button>

        <div class="diff-body" id="diffBody"></div>

        <div class="ledger-foot">
          <input id="manualFactInput" class="input" placeholder="Deftere manuel hafıza satırı ekle (ör: VIP müşteri, öncelik yüksek)..." onkeydown="if(event.key==='Enter')addManualFact()">
          <button class="btn" onclick="addManualFact()">Satır Ekle</button>
        </div>
      </section>

      <!-- 4. Folded Output & Routing Metadata -->
      <section class="answer-card" id="answerCard">
        <div class="answer-body" id="foldAnswer"></div>
        <div class="answer-meta">
          <div class="meta-cell">
            <span class="meta-k">Yönlendirme</span>
            <span class="meta-v" id="metaRoute">local_action</span>
          </div>
          <div class="meta-cell">
            <span class="meta-k">Araç</span>
            <span class="meta-v" id="metaTool">update_email</span>
          </div>
          <div class="meta-cell">
            <span class="meta-k">Gecikme</span>
            <span class="meta-v" id="metaLatency">—</span>
          </div>
          <div class="meta-cell">
            <span class="meta-k">Güven</span>
            <span class="meta-v" id="metaConf">0.94</span>
          </div>
        </div>
      </section>

      <!-- JSON View -->
      <section class="json-box" id="jsonView">
        <div class="json-head">
          <span>POST /v1/statefold</span>
          <button class="btn btn-xs" onclick="copyJson()">Kopyala</button>
        </div>
        <pre class="json-pre" id="jsonPre">{}</pre>
      </section>

      <!-- 5. Onboarding Scenario Cards -->
      <section class="scenarios-section">
        <div class="scenarios-head">
          <div class="sec-title">Hazır Senaryolar</div>
          <div class="sec-meta">Tıklayınca bağlam yüklenir ve gerçek AI çalıştırılır</div>
        </div>
        <div class="scenarios-grid" id="scenariosGrid"></div>
      </section>
    </main>
  </div>
</div>

<script>
const SCENARIOS = [
  {
    id: 'support',
    name: 'Müşteri Desteği',
    stat: 'çelişki + araç',
    desc: 'Eski e-posta adresi yeni adresle güncellenir; eski kayıt düşürülür ve update_email tetiklenir.',
    domain: 'support',
    tools: ['update_email', 'refund_payment', 'check_order'],
    sources: [
      {
        title: 'destek_konusmasi.txt',
        content: 'Kullanıcı: Merhaba, eski adresim ahmet@eski.com idi ama artık ahmet@yeni.com kullanıyorum.\nTemsilci: Hesap numaranız nedir?\nKullanıcı: Sipariş #4821, lütfen e-posta adresimi hemen güncelleyin.'
      }
    ],
    query: 'Kullanıcının güncel e-posta adresini güncelle.',
    initialPreview: {
      raw_tokens: 44,
      fold_tokens: 12,
      compression_ratio: 3.67,
      latency_ms: null,
      output: {
        state: [
          { op: 'DROP', text: 'Eski e-posta: ahmet@eski.com' },
          { op: 'ADD', text: 'Güncel e-posta: ahmet@yeni.com' },
          { op: 'ADD', text: 'Sipariş numarası: #4821' },
          { op: 'ADD', text: 'E-posta güncelleme talebi açık' }
        ],
        fold: 'Sipariş #4821 için kullanıcının e-posta adresi ahmet@eski.com yerine ahmet@yeni.com olarak güncellenmelidir.',
        decision: {
          route: 'local_action',
          tool: 'update_email',
          args: { order_id: '4821', email: 'ahmet@yeni.com' },
          confidence: 0.94
        }
      }
    }
  },
  {
    id: 'contradiction',
    name: 'Eski Bilgi Çelişkisi',
    stat: 'ADD / DROP',
    desc: 'Lansman tarihi 15 Mayıs’tan 28 Mayıs’a kayar, bütçe sabit kalır; eski tarih defterden düşürülür.',
    domain: 'general',
    tools: ['update_calendar'],
    sources: [
      {
        title: 'toplanti_notlari.md',
        content: 'Haftalık toplantı: Lansman tarihini 15 Mayıs olarak planlamıştık.\nGüncelleme: Tasarım ekibi yetişemeyeceğini bildirdi, yeni lansman tarihi 28 Mayıs oldu.\nBütçe 40.000 TL olarak sabit kaldı.'
      }
    ],
    query: 'Güncel lansman tarihi ve bütçe nedir?',
  },
  {
    id: 'security',
    name: 'Güvenlik Olayı',
    stat: 'olay ayıklama',
    desc: 'Gürültülü sunucu kayıtlarından saldırgan IP ve yetki düşürme olayı ayıklanır, block_ip önerilir.',
    domain: 'security',
    tools: ['block_ip', 'revoke_token'],
    sources: [
      {
        title: 'auth_audit.log',
        content: '[08:00] INFO healthcheck ok\n[08:15] INFO cron backup completed\n[09:10] ALERT SSH brute-force detected from 103.45.67.89 (847 failed attempts)\n[09:15] AUDIT deploy-bot role downgraded from admin to deployer'
      }
    ],
    query: 'Saldırgan IP adresi ve deploy-bot güncel yetkisi nedir?',
  },
  {
    id: 'stress',
    name: '50K Log Sıkıştırma',
    stat: '50.000+ karakter',
    desc: 'Binlerce tekrarlı heartbeat satırı arasından kritik saldırı kaydını çökmeden bulup sıkıştırır.',
    domain: 'security',
    tools: ['block_ip'],
    sources: null,
    buildSources: () => {
      const lines = [];
      for (let i = 0; i < 1200; i++) {
        lines.push(`[08:${String(i % 60).padStart(2, '0')}:00] INFO heartbeat ok req=${i}`);
      }
      lines.push('[09:10:00] ALERT SSH brute-force from 103.45.67.89 (847 failed attempts)');
      lines.push('[09:15:00] AUDIT deploy-bot downgraded from admin to deployer');
      return [{ title: 'production_50k.log', content: lines.join('\n') }];
    },
    query: '50K log içindeki saldırgan IP ve yetki değişikliğini özetle.',
  }
];

let sources = [];
let tools = [];
let activeFacts = [];
let lastOps = [];
let lastDropped = [];
let dropsFolded = false;
let sessionId = null;
let lastResponse = null;
let currentScenarioId = 'support';

function estTokens(text) {
  return Math.max(1, Math.round((text || '').length / 3.5));
}

function escapeHtml(s) {
  return String(s || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function renderSources() {
  const el = document.getElementById('sourceList');
  let totalChars = 0;
  let activeCount = 0;
  el.innerHTML = sources.map((s, i) => {
    if (s.enabled) { totalChars += s.content.length; activeCount++; }
    return `
      <div class="source-item ${s.enabled ? '' : 'off'}">
        <div class="source-top">
          <input type="checkbox" ${s.enabled ? 'checked' : ''} onchange="toggleSource(${i})">
          <input class="source-title" value="${escapeHtml(s.title)}" oninput="sources[${i}].title=this.value">
          <span class="source-tok">${estTokens(s.content)} tok</span>
          <button class="icon-x" title="Kaldır" onclick="removeSource(${i})">×</button>
        </div>
        <textarea class="source-body" oninput="updateSource(${i}, this.value)" placeholder="Metin, log, not veya kod yapıştırın...">${escapeHtml(s.content)}</textarea>
      </div>
    `;
  }).join('');
  document.getElementById('sourceStats').textContent = `${activeCount}/${sources.length} parça · ${estTokens('x'.repeat(totalChars))} tok`;
}

function addSource(title = '', content = '') {
  sources.push({
    title: title || `kaynak_${sources.length + 1}.txt`,
    content,
    enabled: true
  });
  renderSources();
}

function toggleSource(i) { sources[i].enabled = !sources[i].enabled; renderSources(); }
function updateSource(i, val) {
  sources[i].content = val;
  let total = 0, activeCount = 0;
  sources.forEach(s => { if (s.enabled) { total += s.content.length; activeCount++; } });
  document.getElementById('sourceStats').textContent = `${activeCount}/${sources.length} parça · ${estTokens('x'.repeat(total))} tok`;
}
function removeSource(i) { sources.splice(i, 1); renderSources(); }

function handleFiles(fileList) {
  Array.from(fileList || []).forEach(file => {
    const reader = new FileReader();
    reader.onload = () => addSource(file.name, String(reader.result || ''));
    reader.readAsText(file);
  });
  document.getElementById('fileInput').value = '';
}

function renderTools() {
  const el = document.getElementById('toolList');
  const active = tools.filter(t => t.enabled).length;
  document.getElementById('toolCount').textContent = `${active} aktif`;
  if (!tools.length) {
    el.innerHTML = `<div class="tool-row"><span class="meta-k">Tanımlı araç yok</span></div>`;
    return;
  }
  el.innerHTML = tools.map((t, i) => `
    <div class="tool-row ${t.enabled ? '' : 'off'}">
      <label class="tool-left">
        <input type="checkbox" ${t.enabled ? 'checked' : ''} onchange="toggleTool(${i})">
        <span class="tool-name">${escapeHtml(t.name)}</span>
      </label>
      <button class="icon-x" title="Sil" onclick="removeTool(${i})">×</button>
    </div>
  `).join('');
}

function toggleTool(i) { tools[i].enabled = !tools[i].enabled; renderTools(); }
function removeTool(i) { tools.splice(i, 1); renderTools(); }
function addTool() {
  const inp = document.getElementById('newToolInput');
  const name = inp.value.trim().replace(/\s+/g, '_');
  if (!name) return;
  if (!tools.some(t => t.name === name)) {
    tools.push({ name, enabled: true });
    renderTools();
  }
  inp.value = '';
}

function renderScenarios() {
  const grid = document.getElementById('scenariosGrid');
  grid.innerHTML = SCENARIOS.map(sc => `
    <button class="sc-card ${sc.id === currentScenarioId ? 'active' : ''}" onclick="selectScenario('${sc.id}', true)">
      <div class="sc-top">
        <span class="sc-name">${escapeHtml(sc.name)}</span>
        <span class="sc-stat">${escapeHtml(sc.stat)}</span>
      </div>
      <div class="sc-desc">${escapeHtml(sc.desc)}</div>
    </button>
  `).join('');
}

function selectScenario(id, autoRun = false) {
  const sc = SCENARIOS.find(x => x.id === id);
  if (!sc) return;
  currentScenarioId = id;
  const built = sc.buildSources ? sc.buildSources() : sc.sources.map(x => ({ ...x }));
  sources = built.map(x => ({ title: x.title, content: x.content, enabled: true }));
  tools = (sc.tools || []).map(name => ({ name, enabled: true }));
  document.getElementById('queryInput').value = sc.query;
  document.getElementById('domainSelect').value = sc.domain || 'general';
  renderSources();
  renderTools();
  renderScenarios();

  if (autoRun) {
    sessionId = null;
    activeFacts = [];
    runFold();
  } else if (sc.initialPreview) {
    applyResult(sc.initialPreview, true);
  }
}

function renderLedger(animateFold = false) {
  const body = document.getElementById('diffBody');
  const handle = document.getElementById('foldHandle');

  const addedTexts = new Set(lastOps.filter(o => o.op === 'ADD').map(o => o.text));
  const droppedRows = lastDropped.map(text => ({ type: 'drop', text }));
  const activeRows = activeFacts.map(text => ({
    type: addedTexts.has(text) ? 'add' : 'keep',
    text
  }));

  const rows = [...droppedRows, ...activeRows];

  if (!rows.length) {
    body.innerHTML = `<div class="diff-row is-keep"><span class="diff-sign">·</span><span class="diff-text">Defter boş. Aşağıdan satır ekleyin veya Çalıştır'a basın.</span><span class="diff-tag"></span></div>`;
  } else {
    body.innerHTML = rows.map(r => {
      if (r.type === 'drop') {
        return `<div class="diff-row is-drop ${dropsFolded ? 'folded' : ''}">
          <span class="diff-sign">−</span>
          <span class="diff-text">${escapeHtml(r.text)}</span>
          <span class="diff-tag">DROP</span>
        </div>`;
      }
      if (r.type === 'add') {
        return `<div class="diff-row is-add">
          <span class="diff-sign">+</span>
          <span class="diff-text">${escapeHtml(r.text)}</span>
          <span class="diff-tag">ADD</span>
        </div>`;
      }
      return `<div class="diff-row is-keep">
        <span class="diff-sign">·</span>
        <span class="diff-text">${escapeHtml(r.text)}</span>
        <span class="diff-tag">AKTİF</span>
      </div>`;
    }).join('');
  }

  document.getElementById('cntAdd').textContent = `+${addedTexts.size} eklenen`;
  document.getElementById('cntDrop').textContent = `−${lastDropped.length} düşürülen`;
  document.getElementById('cntKeep').textContent = `${activeFacts.length} aktif satır`;

  if (lastDropped.length > 0) {
    handle.classList.add('show');
    document.getElementById('foldHandleLabel').textContent = dropsFolded
      ? `${lastDropped.length} düşürülen satır katlandı`
      : `${lastDropped.length} düşürülen satır açık`;
    document.getElementById('foldHandleAction').textContent = dropsFolded ? 'göster' : 'katla';
  } else {
    handle.classList.remove('show');
  }

  /* Fold animation: show DROP lines briefly, then fold them cleanly */
  if (animateFold && lastDropped.length > 0) {
    dropsFolded = false;
    handle.classList.add('show');
    document.getElementById('foldHandleLabel').textContent = `${lastDropped.length} düşürülen satır katlanıyor...`;
    document.getElementById('foldHandleAction').textContent = '';
    setTimeout(() => {
      dropsFolded = true;
      document.querySelectorAll('.diff-row.is-drop').forEach(el => el.classList.add('folded'));
      document.getElementById('foldHandleLabel').textContent = `${lastDropped.length} düşürülen satır katlandı`;
      document.getElementById('foldHandleAction').textContent = 'göster';
    }, 650);
  }
}

function toggleFoldedDrops() {
  dropsFolded = !dropsFolded;
  document.querySelectorAll('.diff-row.is-drop').forEach(el => el.classList.toggle('folded', dropsFolded));
  document.getElementById('foldHandleLabel').textContent = dropsFolded
    ? `${lastDropped.length} düşürülen satır katlandı`
    : `${lastDropped.length} düşürülen satır açık`;
  document.getElementById('foldHandleAction').textContent = dropsFolded ? 'göster' : 'katla';
}

function addManualFact() {
  const inp = document.getElementById('manualFactInput');
  const text = inp.value.trim();
  if (!text) return;
  if (!activeFacts.includes(text)) {
    activeFacts.push(text);
    lastOps.push({ op: 'ADD', text });
  }
  inp.value = '';
  renderLedger(false);
}

function applyResult(data, isPreview = false) {
  lastResponse = data;
  const out = data.output || {};
  const ops = Array.isArray(out.state) ? out.state : [];
  lastOps = ops;

  const added = ops.filter(o => o.op === 'ADD').map(o => o.text);
  const dropped = ops.filter(o => o.op === 'DROP').map(o => o.text);
  lastDropped = dropped;

  if (isPreview) {
    activeFacts = [...added];
  } else {
    const dropSet = new Set(dropped.map(x => x.toLowerCase()));
    activeFacts = activeFacts.filter(f => !dropSet.has(f.toLowerCase()));
    added.forEach(a => {
      if (!activeFacts.some(f => f.toLowerCase() === a.toLowerCase())) {
        activeFacts.push(a);
      }
    });
  }

  const rawTok = Number(data.raw_tokens || 1);
  const foldTok = Number(data.fold_tokens || 1);
  const savedPct = Math.max(0, Math.round((1 - foldTok / Math.max(1, rawTok)) * 100));
  const ratio = Number(data.compression_ratio || (rawTok / Math.max(1, foldTok))).toFixed(1);

  /* Concrete factual summary — never a marketing slogan */
  const parts = [];
  parts.push(`${added.length} satır eklendi`);
  if (dropped.length > 0) parts.push(`${dropped.length} çelişki düşürüldü`);
  parts.push(`−${savedPct}% token`);
  document.getElementById('deltaHeadline').textContent = parts.join(', ');

  document.getElementById('sessionSub').textContent = isPreview
    ? 'örnek durum · canlı çalıştırmak için Çalıştır’a basın'
    : `oturum ${sessionId ? sessionId.slice(0, 8) : 'tekil'} · ${activeFacts.length} aktif hafıza satırı`;

  document.getElementById('tokBefore').textContent = `${rawTok.toLocaleString('tr-TR')} tok`;
  document.getElementById('tokAfter').textContent = `${foldTok.toLocaleString('tr-TR')} tok`;
  document.getElementById('tokSaved').textContent = `−${savedPct}% · ${ratio}× sıkıştırma`;

  const fillPct = Math.min(100, Math.max(4, Math.round((foldTok / Math.max(1, rawTok)) * 100)));
  document.getElementById('tokenFill').style.width = `${fillPct}%`;

  document.getElementById('foldAnswer').textContent = out.fold || '—';

  const dec = out.decision || {};
  document.getElementById('metaRoute').textContent = dec.route || '—';
  document.getElementById('metaTool').textContent = dec.tool || 'yok';
  document.getElementById('metaLatency').textContent = data.latency_ms != null ? `${Math.round(data.latency_ms)} ms` : 'örnek';
  document.getElementById('metaConf').textContent = dec.confidence != null ? Number(dec.confidence).toFixed(2) : '—';

  document.getElementById('jsonPre').textContent = JSON.stringify(data, null, 2);

  dropsFolded = false;
  renderLedger(!isPreview && dropped.length > 0);
}

async function runFold() {
  const errEl = document.getElementById('errorBar');
  errEl.classList.remove('show');

  const query = document.getElementById('queryInput').value.trim();
  const activeChunks = sources.filter(s => s.enabled && s.content.trim());
  const rawContext = activeChunks.map(s => `[${s.title}]\n${s.content.trim()}`).join('\n\n') || query;

  if (!query) {
    errEl.textContent = 'Çalıştırmak için bir soru veya komut yazın.';
    errEl.classList.add('show');
    return;
  }

  const btn = document.getElementById('runBtn');
  const root = document.getElementById('appRoot');
  btn.disabled = true;
  btn.textContent = 'Katlanıyor...';
  root.classList.add('running');

  try {
    const res = await fetch('/v1/statefold', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        raw_context: rawContext,
        query,
        domain: document.getElementById('domainSelect').value,
        tools: tools.filter(t => t.enabled).map(t => t.name),
        current_state: activeFacts,
        session_id: sessionId || 'new'
      })
    });
    if (!res.ok) {
      const txt = await res.text();
      throw new Error(`HTTP ${res.status}: ${txt.slice(0, 220)}`);
    }
    const data = await res.json();
    if (data.session_id) sessionId = data.session_id;
    applyResult(data, false);
  } catch (e) {
    errEl.textContent = `İstek başarısız: ${e.message}`;
    errEl.classList.add('show');
  } finally {
    btn.disabled = false;
    btn.textContent = 'Çalıştır';
    root.classList.remove('running');
  }
}

function resetSession() {
  sessionId = null;
  activeFacts = [];
  lastOps = [];
  lastDropped = [];
  dropsFolded = false;
  document.getElementById('deltaHeadline').textContent = 'Oturum sıfırlandı';
  document.getElementById('sessionSub').textContent = 'yeni oturum hazır';
  renderLedger(false);
}

function setView(mode) {
  const isJson = mode === 'json';
  document.getElementById('tabLedger').classList.toggle('active', !isJson);
  document.getElementById('tabJson').classList.toggle('active', isJson);
  document.getElementById('ledgerView').style.display = isJson ? 'none' : 'block';
  document.getElementById('answerCard').style.display = isJson ? 'none' : 'block';
  document.getElementById('jsonView').classList.toggle('show', isJson);
}

function copyJson() {
  navigator.clipboard.writeText(document.getElementById('jsonPre').textContent || '');
}

function toggleTheme() {
  const html = document.documentElement;
  const next = html.getAttribute('data-theme') === 'paper' ? 'charcoal' : 'paper';
  html.setAttribute('data-theme', next);
  document.getElementById('themeBtn').textContent = next === 'paper' ? 'Koyu Gri' : 'Kağıt Kremi';
  try { localStorage.setItem('sf_theme', next); } catch (_) {}
}

async function loadHealth() {
  try {
    const r = await fetch('/health');
    const h = await r.json();
    document.getElementById('healthMeta').textContent = `${h.model || 'ai'} · ${h.vram_mode || 'low'} VRAM`;
  } catch (_) {
    document.getElementById('healthMeta').textContent = 'bağlantı yok';
  }
}

/* Init: restore theme, load health, populate default scenario with live visible ledger */
(function init() {
  try {
    const saved = localStorage.getItem('sf_theme');
    if (saved === 'charcoal') {
      document.documentElement.setAttribute('data-theme', 'charcoal');
      document.getElementById('themeBtn').textContent = 'Kağıt Kremi';
    }
  } catch (_) {}
  loadHealth();
  selectScenario('support', false);
})();
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
