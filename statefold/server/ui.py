"""StateFold SaaS Console — Zero-AI-slop, Linear/Vercel-grade developer workbench."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>StateFold — Context Folding &amp; State Engine</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23111114'/%3E%3Cpath d='M7 11.5L16 7l9 4.5-9 4.5-9-4.5z' fill='%233b82f6'/%3E%3Cpath d='M7 16.5l9 4.5 9-4.5' fill='none' stroke='%23e4e4e7' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3Cpath d='M7 21.5l9 4.5 9-4.5' fill='none' stroke='%2371717a' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#09090b;
  --bg-sidebar:#0c0c0f;
  --bg-surface:#111114;
  --bg-input:#0a0a0d;
  --bg-hover:#18181c;
  --border:#222227;
  --border-strong:#34343c;
  --fg:#f4f4f5;
  --fg2:#a1a1aa;
  --fg3:#71717a;
  --accent:#3b82f6;
  --accent-hover:#2563eb;
  --accent-soft:rgba(59,130,246,0.12);
  --green:#22c55e;
  --green-soft:rgba(34,197,94,0.10);
  --green-border:rgba(34,197,94,0.24);
  --green-fg:#bbf7d0;
  --red:#ef4444;
  --red-soft:rgba(239,68,68,0.10);
  --red-border:rgba(239,68,68,0.24);
  --red-fg:#fecaca;
  --amber:#f59e0b;
  --amber-soft:rgba(245,158,11,0.12);
  --mono:'Cascadia Code','JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,monospace;
  --sans:-apple-system,BlinkMacSystemFont,'Inter','Segoe UI',Roboto,sans-serif;
}
[data-theme="light"]{
  --bg:#fafafa;
  --bg-sidebar:#f4f4f5;
  --bg-surface:#ffffff;
  --bg-input:#ffffff;
  --bg-hover:#e4e4e7;
  --border:#e4e4e7;
  --border-strong:#d4d4d8;
  --fg:#09090b;
  --fg2:#52525b;
  --fg3:#71717a;
  --accent:#2563eb;
  --accent-hover:#1d4ed8;
  --accent-soft:rgba(37,99,235,0.09);
  --green:#16a34a;
  --green-soft:rgba(22,163,74,0.08);
  --green-border:rgba(22,163,74,0.22);
  --green-fg:#14532d;
  --red:#dc2626;
  --red-soft:rgba(220,38,38,0.08);
  --red-border:rgba(220,38,38,0.22);
  --red-fg:#7f1d1d;
  --amber:#d97706;
  --amber-soft:rgba(217,119,6,0.10);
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
}
button,input,textarea,select{font-family:inherit;color:inherit}
svg.ico{width:15px;height:15px;stroke:currentColor;fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0}

/* App Shell */
.shell{display:grid;grid-template-columns:224px minmax(0,1fr);height:100vh;overflow:hidden}
@media(max-width:920px){.shell{grid-template-columns:1fr;height:auto;min-height:100vh;overflow:visible}}

/* Sidebar */
.sidebar{
  background:var(--bg-sidebar);
  border-right:1px solid var(--border);
  display:flex;
  flex-direction:column;
  justify-content:space-between;
  padding:12px;
  gap:16px;
}
@media(max-width:920px){.sidebar{border-right:none;border-bottom:1px solid var(--border);padding:10px 16px}}
.brand-row{
  display:flex;
  align-items:center;
  justify-content:space-between;
  padding:4px 6px 8px;
}
.brand-lockup{display:flex;align-items:center;gap:9px}
.brand-name{font-weight:600;font-size:14.5px;letter-spacing:-0.02em}
.brand-ver{
  font-family:var(--mono);
  font-size:11px;
  color:var(--fg3);
  padding:1px 6px;
  border:1px solid var(--border);
  border-radius:4px;
}
.nav{display:flex;flex-direction:column;gap:2px}
@media(max-width:920px){.nav{flex-direction:row;flex-wrap:wrap}}
.nav-item{
  height:32px;
  padding:0 10px;
  border-radius:6px;
  border:1px solid transparent;
  background:transparent;
  color:var(--fg2);
  font-size:13px;
  font-weight:500;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  cursor:pointer;
  transition:background .12s,color .12s;
  text-align:left;
}
.nav-item-left{display:flex;align-items:center;gap:8px}
.nav-item:hover{background:var(--bg-hover);color:var(--fg)}
.nav-item.active{background:var(--bg-surface);color:var(--fg);border-color:var(--border)}
.nav-count{font-family:var(--mono);font-size:11px;color:var(--fg3)}

.sidebar-foot{
  border-top:1px solid var(--border);
  padding-top:12px;
  display:flex;
  flex-direction:column;
  gap:8px;
}
.sys-box{
  padding:8px 10px;
  border-radius:6px;
  border:1px solid var(--border);
  background:var(--bg-surface);
  display:flex;
  flex-direction:column;
  gap:4px;
}
.sys-row{display:flex;align-items:center;justify-content:space-between;font-size:11.5px;color:var(--fg2)}
.sys-val{font-family:var(--mono);color:var(--fg);font-weight:500}
.sys-ok{color:var(--green);font-weight:600}
.foot-actions{display:flex;gap:6px}

/* Main Column */
.main{display:flex;flex-direction:column;min-width:0;min-height:0;overflow:hidden}
@media(max-width:920px){.main{overflow:visible}}

.topbar{
  height:48px;
  padding:0 20px;
  border-bottom:1px solid var(--border);
  background:var(--bg);
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  flex-shrink:0;
}
.topbar-title{display:flex;align-items:center;gap:10px;min-width:0}
.topbar-title h1{font-size:14px;font-weight:600;letter-spacing:-0.01em}
.topbar-sub{font-size:12px;color:var(--fg3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.topbar-right{display:flex;align-items:center;gap:8px;flex-shrink:0}

/* Controls */
.btn{
  height:30px;
  padding:0 10px;
  border-radius:6px;
  border:1px solid var(--border);
  background:var(--bg-surface);
  color:var(--fg2);
  font-size:12px;
  font-weight:500;
  display:inline-flex;
  align-items:center;
  gap:6px;
  cursor:pointer;
  transition:background .12s,color .12s,border-color .12s;
}
.btn:hover{background:var(--bg-hover);color:var(--fg);border-color:var(--border-strong)}
.btn.active{background:var(--accent-soft);color:var(--accent);border-color:rgba(59,130,246,0.35)}
.btn.session-on{color:var(--green);border-color:var(--green-border);background:var(--green-soft)}
.btn-sm{height:26px;padding:0 8px;font-size:11.5px}

.btn-primary{
  height:32px;
  padding:0 14px;
  border-radius:6px;
  border:none;
  background:var(--accent);
  color:#fff;
  font-size:12.5px;
  font-weight:600;
  display:inline-flex;
  align-items:center;
  gap:6px;
  cursor:pointer;
  transition:background .12s;
}
.btn-primary:hover{background:var(--accent-hover)}
.btn-primary:disabled{opacity:.55;cursor:wait}

.select-pill{
  height:30px;
  padding:0 8px;
  border-radius:6px;
  border:1px solid var(--border);
  background:var(--bg-surface);
  color:var(--fg);
  font-size:12px;
  outline:none;
  cursor:pointer;
}
.select-pill:focus{border-color:var(--accent)}

/* Views */
.view{display:none;flex:1;min-height:0;overflow:hidden}
.view.active{display:flex;flex-direction:column}
@media(max-width:920px){.view{overflow:visible}}

/* Settings Bar */
.config-bar{
  display:none;
  padding:12px 20px;
  border-bottom:1px solid var(--border);
  background:var(--bg-surface);
  gap:12px;
  flex-wrap:wrap;
  align-items:flex-end;
}
.config-bar.show{display:flex}
.field{display:flex;flex-direction:column;gap:4px;min-width:160px;flex:1}
.field-label{font-size:12px;color:var(--fg2);font-weight:500}
.ctrl{
  height:32px;
  padding:0 10px;
  border-radius:6px;
  border:1px solid var(--border);
  background:var(--bg-input);
  color:var(--fg);
  font-size:12.5px;
  outline:none;
}
.ctrl:focus{border-color:var(--accent)}

/* Split Workbench */
.workbench{
  flex:1;
  display:grid;
  grid-template-columns:minmax(0,1.05fr) minmax(0,0.95fr);
  min-height:0;
}
@media(max-width:960px){.workbench{grid-template-columns:1fr}}

.pane{
  padding:16px 20px;
  display:flex;
  flex-direction:column;
  gap:12px;
  min-width:0;
  min-height:0;
  overflow-y:auto;
}
.pane-left{border-right:1px solid var(--border)}
@media(max-width:960px){.pane-left{border-right:none;border-bottom:1px solid var(--border)}}

.toolbar{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
.presets{display:flex;align-items:center;gap:4px;flex-wrap:wrap}
.preset{
  height:26px;
  padding:0 9px;
  border-radius:5px;
  border:1px solid var(--border);
  background:transparent;
  color:var(--fg2);
  font-size:12px;
  font-weight:500;
  cursor:pointer;
  transition:all .12s;
}
.preset:hover{color:var(--fg);border-color:var(--border-strong);background:var(--bg-hover)}
.preset.active{color:var(--fg);background:var(--bg-surface);border-color:var(--fg3)}
.preset-stress{color:var(--amber);border-color:rgba(245,158,11,0.3)}
.preset-stress:hover{background:var(--amber-soft);color:var(--amber);border-color:var(--amber)}

.seg{
  display:inline-flex;
  background:var(--bg-input);
  border:1px solid var(--border);
  border-radius:6px;
  padding:2px;
}
.seg-btn{
  height:22px;
  padding:0 9px;
  border:none;
  border-radius:4px;
  background:transparent;
  color:var(--fg3);
  font-size:11.5px;
  font-weight:500;
  cursor:pointer;
}
.seg-btn.active{background:var(--bg-hover);color:var(--fg)}

.textarea{
  width:100%;
  flex:1;
  min-height:220px;
  padding:12px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-input);
  color:var(--fg);
  font-size:13px;
  line-height:1.55;
  resize:vertical;
  outline:none;
}
.textarea:focus{border-color:var(--accent)}

.input{
  width:100%;
  height:36px;
  padding:0 12px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-input);
  color:var(--fg);
  font-size:13px;
  outline:none;
}
.input:focus{border-color:var(--accent)}

.pane-footer{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
}
.meta-mono{font-size:12px;color:var(--fg3);font-family:var(--mono)}
.error-banner{
  display:none;
  padding:10px 12px;
  border-radius:6px;
  border:1px solid var(--red-border);
  background:var(--red-soft);
  color:var(--red-fg);
  font-size:12.5px;
}
.error-banner.show{display:block}

/* Empty State */
.empty-state{
  margin:auto;
  max-width:340px;
  text-align:center;
  display:flex;
  flex-direction:column;
  align-items:center;
  gap:10px;
  padding:24px 12px;
}
.empty-title{font-size:14px;font-weight:600;color:var(--fg)}
.empty-desc{font-size:12.5px;color:var(--fg2);line-height:1.5}

/* Output Hierarchy */
.result-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  padding:12px 14px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-surface);
}
.route-group{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.badge{
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:600;
  padding:2px 8px;
  border-radius:4px;
}
.badge-big_llm{background:var(--accent-soft);color:var(--accent)}
.badge-local_action{background:var(--green-soft);color:var(--green)}
.badge-abort{background:var(--red-soft);color:var(--red)}
.tool-code{font-family:var(--mono);font-size:12px;color:var(--fg2)}
.metric-strip{display:flex;align-items:center;gap:14px;font-family:var(--mono);font-size:12px;color:var(--fg2)}
.metric-strong{color:var(--fg);font-weight:600}

.section-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  font-size:12px;
  font-weight:600;
  color:var(--fg2);
}
.fold-card{
  padding:14px;
  border-radius:8px;
  border:1px solid var(--border-strong);
  background:var(--bg-surface);
  font-size:13.5px;
  line-height:1.6;
  color:var(--fg);
  white-space:pre-wrap;
  word-break:break-word;
}
.ops{display:flex;flex-direction:column;gap:6px}
.op{
  display:flex;
  align-items:flex-start;
  gap:8px;
  padding:7px 10px;
  border-radius:6px;
  font-size:12.5px;
  line-height:1.45;
  word-break:break-word;
}
.op.add{background:var(--green-soft);color:var(--green-fg);border:1px solid var(--green-border)}
.op.drop{background:var(--red-soft);color:var(--red-fg);border:1px solid var(--red-border)}
.op-tag{font-family:var(--mono);font-size:10.5px;font-weight:700;flex-shrink:0;margin-top:1px}
.op.add .op-tag{color:var(--green)}
.op.drop .op-tag{color:var(--red)}

.code-block{
  padding:12px 14px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-input);
  font-family:var(--mono);
  font-size:12px;
  line-height:1.55;
  color:var(--fg2);
  white-space:pre-wrap;
  word-break:break-word;
  overflow:auto;
}
.json-key{color:#38bdf8}
.json-str{color:#4ade80}
.json-num{color:#fbbf24}
.json-bool{color:#c084fc}
.json-null{color:#f87171}

/* Sessions & API Views */
.page-pad{padding:20px;display:flex;flex-direction:column;gap:16px;overflow-y:auto;flex:1}
.grid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media(max-width:960px){.grid-3{grid-template-columns:1fr}}
.panel{
  padding:14px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-surface);
  display:flex;
  flex-direction:column;
  gap:10px;
}
.kbd{
  font-family:var(--mono);
  font-size:11px;
  padding:1px 5px;
  border-radius:4px;
  border:1px solid var(--border);
  color:var(--fg3);
}
</style>
</head>
<body>
<div class="shell">
  <!-- Sidebar -->
  <aside class="sidebar">
    <div style="display:flex;flex-direction:column;gap:12px">
      <div class="brand-row">
        <div class="brand-lockup">
          <svg width="22" height="22" viewBox="0 0 32 32" aria-hidden="true">
            <rect width="32" height="32" rx="7" fill="var(--bg-surface)" stroke="var(--border-strong)"/>
            <path d="M7 11.5L16 7l9 4.5-9 4.5-9-4.5z" fill="var(--accent)"/>
            <path d="M7 16.5l9 4.5 9-4.5" fill="none" stroke="var(--fg)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M7 21.5l9 4.5 9-4.5" fill="none" stroke="var(--fg3)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span class="brand-name">StateFold</span>
        </div>
        <span class="brand-ver">v1.0</span>
      </div>

      <nav class="nav" aria-label="Primary">
        <button class="nav-item active" id="navWorkbench" onclick="switchView('workbench')">
          <span class="nav-item-left">
            <svg class="ico" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 3v18"/></svg>
            <span data-tr="Çalışma Alanı" data-en="Workbench">Çalışma Alanı</span>
          </span>
        </button>
        <button class="nav-item" id="navSessions" onclick="switchView('sessions')">
          <span class="nav-item-left">
            <svg class="ico" viewBox="0 0 24 24"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>
            <span data-tr="Oturum Hafızası" data-en="Session Memory">Oturum Hafızası</span>
          </span>
          <span class="nav-count" id="navMemCount">0</span>
        </button>
        <button class="nav-item" id="navApi" onclick="switchView('api')">
          <span class="nav-item-left">
            <svg class="ico" viewBox="0 0 24 24"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
            <span data-tr="API ve MCP" data-en="API & MCP">API ve MCP</span>
          </span>
        </button>
      </nav>
    </div>

    <div class="sidebar-foot">
      <div class="sys-box">
        <div class="sys-row"><span data-tr="Durum" data-en="Status">Durum</span><span class="sys-ok" id="sysStatus">Online</span></div>
        <div class="sys-row"><span>VRAM</span><span class="sys-val" id="sysVram">0 MB</span></div>
        <div class="sys-row"><span data-tr="Kapasite" data-en="Limit">Kapasite</span><span class="sys-val">2M chars</span></div>
      </div>
      <div class="foot-actions">
        <button class="btn" style="flex:1;justify-content:center" onclick="toggleTheme()" aria-label="Toggle theme">
          <svg class="ico" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>
          <span id="themeLabel" data-tr="Açık" data-en="Light">Açık</span>
        </button>
        <button class="btn" style="flex:1;justify-content:center" onclick="toggleLang()" aria-label="Toggle language">
          <span id="langLabel">TR</span>
        </button>
      </div>
    </div>
  </aside>

  <!-- Main Content -->
  <div class="main">
    <header class="topbar">
      <div class="topbar-title">
        <h1 id="pageTitle" data-tr="Çalışma Alanı" data-en="Workbench">Çalışma Alanı</h1>
        <span class="topbar-sub" id="headerMeta">Instant · 0 MB VRAM</span>
      </div>
      <div class="topbar-right">
        <select class="select-pill" id="engineSelect" onchange="onEngineChange()" aria-label="Engine mode">
          <option value="instant">Instant · 0 MB VRAM (&lt;20ms)</option>
          <option value="deep">Deep LLM · Pre-folded</option>
        </select>
        <button class="btn" id="sessionBtn" onclick="toggleSession()">
          <span id="sessionText" data-tr="Yeni Oturum" data-en="New Session">Yeni Oturum</span>
        </button>
        <button class="btn" id="settingsBtn" onclick="toggleSettings()">
          <svg class="ico" viewBox="0 0 24 24"><line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/></svg>
          <span data-tr="Parametreler" data-en="Parameters">Parametreler</span>
        </button>
      </div>
    </header>

    <!-- View 1: Workbench -->
    <div class="view active" id="viewWorkbench">
      <div class="config-bar" id="settingsBar">
        <div class="field">
          <label class="field-label" data-tr="Alan (Domain)" data-en="Domain">Alan (Domain)</label>
          <select class="ctrl" id="domainSelect">
            <option value="general">general</option>
            <option value="support">support</option>
            <option value="code">code</option>
            <option value="security">security</option>
            <option value="finance">finance</option>
            <option value="roleplay">roleplay</option>
            <option value="chat">chat</option>
            <option value="devops_infra">devops_infra</option>
            <option value="erp_crm_hr">erp_crm_hr</option>
            <option value="document">document</option>
          </select>
        </div>
        <div class="field" style="flex:2">
          <label class="field-label" data-tr="Araçlar (virgülle ayır)" data-en="Tools (comma-separated)">Araçlar (virgülle ayır)</label>
          <input class="ctrl" type="text" id="toolsInput" placeholder="update_email, refund_payment, block_ip">
        </div>
      </div>

      <main class="workbench">
        <!-- Left Input -->
        <section class="pane pane-left">
          <div class="toolbar">
            <div class="presets" id="examples"></div>
            <div class="seg">
              <button class="seg-btn active" id="inModeForm" onclick="setInputMode('form')">Form</button>
              <button class="seg-btn" id="inModeJson" onclick="setInputMode('json')">JSON</button>
            </div>
          </div>

          <div id="formInputWrap" style="display:flex;flex-direction:column;gap:10px;flex:1;min-height:0">
            <textarea class="textarea" id="contextArea" oninput="updateInputStats()" placeholder="Ham bağlamı, sohbet geçmişini veya 100K+ karakterlik log dosyasını yapıştır..."></textarea>
            <input class="input" id="queryInput" type="text" placeholder="Soru (Query)">
          </div>

          <div id="jsonInputWrap" style="display:none;flex:1;min-height:0">
            <textarea class="textarea" id="rawPayloadArea" style="font-family:var(--mono);font-size:12px"></textarea>
          </div>

          <div class="error-banner" id="errorBanner" role="alert"></div>

          <div class="pane-footer">
            <span class="meta-mono" id="inputStats">0 chars · ~0 tok</span>
            <div style="display:flex;align-items:center;gap:8px">
              <span class="kbd">Ctrl+Enter</span>
              <button class="btn-primary" id="runBtn" onclick="runStateFold()">
                <svg class="ico" viewBox="0 0 24 24"><polygon points="5 3 19 12 5 21 5 3"/></svg>
                <span id="runBtnText" data-tr="Çalıştır" data-en="Run">Çalıştır</span>
              </button>
            </div>
          </div>
        </section>

        <!-- Right Output -->
        <section class="pane">
          <div class="toolbar">
            <span class="meta-mono" id="outMeta" data-tr="Hazır" data-en="Ready">Hazır</span>
            <div style="display:flex;align-items:center;gap:6px">
              <button class="btn btn-sm" id="copyBtn" style="display:none" onclick="copyJson()">
                <svg class="ico" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
                <span id="copyBtnText" data-tr="Kopyala" data-en="Copy">Kopyala</span>
              </button>
              <div class="seg">
                <button class="seg-btn active" id="outModePreview" onclick="setOutputMode('preview')">Preview</button>
                <button class="seg-btn" id="outModeJson" onclick="setOutputMode('json')">JSON</button>
              </div>
            </div>
          </div>

          <div id="outEmpty" class="empty-state">
            <svg class="ico" style="width:28px;height:28px;color:var(--fg3)" viewBox="0 0 24 24"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>
            <div class="empty-title" data-tr="Bağlamı katlamaya hazır" data-en="Ready to fold context">Bağlamı katlamaya hazır</div>
            <div class="empty-desc" data-tr="Soldan bir senaryo seç veya kendi uzun verini yapıştırıp Çalıştır'a bas. Çelişkiler anında çözülür, 0 MB VRAM harcanır." data-en="Pick a scenario or paste any long log on the left and press Run. Contradictions resolve instantly with 0 MB VRAM.">Soldan bir senaryo seç veya kendi uzun verini yapıştırıp Çalıştır'a bas. Çelişkiler anında çözülür, 0 MB VRAM harcanır.</div>
          </div>

          <div id="outPreview" style="display:none;flex-direction:column;gap:14px">
            <div class="result-head">
              <div class="route-group">
                <span class="badge" id="routeBadge">-</span>
                <span class="tool-code" id="toolInfo"></span>
              </div>
              <div class="metric-strip">
                <span id="latencyText" class="metric-strong">0ms</span>
                <span id="ratioText">1x</span>
                <span id="confText">0%</span>
              </div>
            </div>

            <div style="display:flex;flex-direction:column;gap:6px">
              <div class="section-head">
                <span data-tr="Katlanmış Özet (Fold)" data-en="Folded Summary">Katlanmış Özet (Fold)</span>
                <span class="meta-mono" id="tokDelta"></span>
              </div>
              <div class="fold-card" id="foldContent"></div>
            </div>

            <div style="display:flex;flex-direction:column;gap:6px" id="opsWrap">
              <div class="section-head">
                <span data-tr="Durum Değişiklikleri (DROP / ADD)" data-en="State Delta (DROP / ADD)">Durum Değişiklikleri (DROP / ADD)</span>
                <span class="meta-mono" id="opsCount">0</span>
              </div>
              <div class="ops" id="stateOps"></div>
            </div>
          </div>

          <pre class="code-block" id="outJson" style="display:none;flex:1"></pre>
        </section>
      </main>
    </div>

    <!-- View 2: Sessions -->
    <div class="view" id="viewSessions">
      <div class="page-pad">
        <div class="toolbar">
          <div>
            <div style="font-weight:600;font-size:14px" data-tr="Çok Turlu Oturum Hafızası" data-en="Multi-Turn Session Memory">Çok Turlu Oturum Hafızası</div>
            <div style="font-size:12.5px;color:var(--fg2)" data-tr="Oturum açıkken turlar arası çelişen bilgiler otomatik düşürülür (DROP) ve güncel gerçekler biriktirilir (ADD)." data-en="When a session is active, superseded facts are dropped and current truth accumulates across turns.">Oturum açıkken turlar arası çelişen bilgiler otomatik düşürülür (DROP) ve güncel gerçekler biriktirilir (ADD).</div>
          </div>
          <button class="btn" onclick="toggleSession()" data-tr="Oturumu Başlat / Sıfırla" data-en="Start / Reset Session">Oturumu Başlat / Sıfırla</button>
        </div>
        <div class="grid-3">
          <div class="panel">
            <div class="section-head"><span data-tr="Aktif Gerçekler" data-en="Active Facts">Aktif Gerçekler</span><span class="meta-mono" id="activeCount">0</span></div>
            <div class="ops" id="activeFacts"><span class="meta-mono">Empty</span></div>
          </div>
          <div class="panel">
            <div class="section-head"><span data-tr="Düşürülenler (DROP)" data-en="Dropped Facts">Düşürülenler (DROP)</span><span class="meta-mono" id="droppedCount">0</span></div>
            <div class="ops" id="droppedFacts"><span class="meta-mono">Empty</span></div>
          </div>
          <div class="panel">
            <div class="section-head"><span data-tr="Tur Geçmişi" data-en="Turn History">Tur Geçmişi</span><span class="meta-mono" id="turnCount">0</span></div>
            <div class="ops" id="turnHistory"><span class="meta-mono">Empty</span></div>
          </div>
        </div>
      </div>
    </div>

    <!-- View 3: API & MCP -->
    <div class="view" id="viewApi">
      <div class="page-pad">
        <div class="panel">
          <div class="section-head"><span>REST API — POST /v1/statefold</span><span class="meta-mono">http://127.0.0.1:7870</span></div>
          <pre class="code-block">curl -X POST http://127.0.0.1:7870/v1/statefold \
  -H "Content-Type: application/json" \
  -d '{
    "raw_context": "Old email: a@old.com\nCustomer: Changed email to a@new.com",
    "query": "What is the current email?",
    "domain": "support",
    "tools": ["update_email"],
    "engine": "instant"
  }'</pre>
        </div>
        <div class="panel">
          <div class="section-head"><span>MCP Server — statefold/mcp/tool.py</span><span class="meta-mono">FastMCP</span></div>
          <pre class="code-block">{
  "mcpServers": {
    "statefold": {
      "command": "python",
      "args": ["statefold/mcp/tool.py"]
    }
  }
}</pre>
        </div>
      </div>
    </div>
  </div>
</div>

<script>
let currentLang = 'tr';
let sessionId = null;
let activeFacts = [];
let droppedFacts = [];
let turnResults = [];
let lastRawJson = null;
let inputMode = 'form';
let outputMode = 'preview';
let selectedExIdx = 0;

function buildStressLog() {
  const lines = [];
  for (let i = 1; i <= 600; i++) {
    lines.push(`[08:${String(i%60).padStart(2,'0')}:${String((i*7)%60).padStart(2,'0')}] [INFO] service=gateway heartbeat status=200 ok req_id=hb-${i} latency=3ms`);
  }
  lines.push('[09:00:12] [INFO] IAM Policy v1: User "deploy-bot" has role: admin (full access)');
  lines.push('[09:02:45] [INFO] Customer email record: ali@eskifirma.com');
  for (let i = 601; i <= 1100; i++) {
    lines.push(`[09:${String(i%60).padStart(2,'0')}:00] [DEBUG] metrics flushed batch=${i} queue=0`);
  }
  lines.push('[09:14:03] [ALERT] SSH brute-force: 847 failed attempts from 103.45.67.89');
  lines.push('[09:15:20] [AUDIT] Security Audit: deploy-bot downgraded to role: deployer (read + deploy only)');
  lines.push('[09:16:05] [CUSTOMER] E-postamı değiştirdim, artık ali@eskifirma.com değil ali@yenifirma.com');
  return lines.join('\n');
}

const EXAMPLES = {
  tr: [
    {label:'Destek', ctx:'[09:12] Müşteri: Geçen ay faturamda 2 kez 149$ kesilmiş (#INV-8821).\n[09:14] Müşteri: Hesap e-postam artık ali@eskifirma.com değil, ali@yenifirma.com.', q:'E-postayı güncelle ve çift ücret iadesini yönlendir.', domain:'support', tools:'update_email, refund_payment'},
    {label:'Kod Hatası', ctx:'File: api/routes.py:142\nTypeError: NoneType has no attribute "id"\nStack: get_user() -> db.query(User).filter_by(email=req.email).first()\nReq: POST /api/users/profile {"email":"test@x.com"}', q:'Hatayı analiz et ve düzeltme öner.', domain:'code', tools:''},
    {label:'Güvenlik', ctx:'[ALERT] SSH brute-force: 847 failed attempts from 103.45.67.89\n[INFO] Last login: admin@192.168.1.5 (2 hours ago)\n[WARN] User "deploy-bot" has stale API key (183 days)', q:'Acil güvenlik aksiyonlarını belirle.', domain:'security', tools:'block_ip, rotate_key'},
    {label:'Çelişki', ctx:'README.md: Python >= 3.8 gerekli\npyproject.toml: requires-python = ">=3.11"\nCI pipeline: Python 3.11.7 kullanılıyor\nFAQ (eski): Minimum Python 3.8', q:'Bu proje hangi Python versiyonunu gerektiriyor?', domain:'code', tools:''},
    {label:'RP Hafıza', ctx:'[Turn 1] Elara: Benim adım Elara, bir büyücüyüm.\n[Turn 5] Elara: Aslında büyücü değilim, o bir yalandı. Ben bir hırsızım.\n[Turn 8] Yardımcı: Elara bir büyücü olarak devam etti.', q:"Elara'nın gerçek mesleği ne?", domain:'roleplay', tools:''},
    {label:'100K Log Stres', stress:true, q:'Saldırgan IP, güncel rol ve güncel e-posta nedir?', domain:'security', tools:'block_ip, update_email'}
  ],
  en: [
    {label:'Support', ctx:'[09:12] Customer: Charged twice $149 last month (#INV-8821).\n[09:14] Customer: My email is no longer ali@oldco.com, it is ali@newco.com.', q:'Update email and route the double charge refund.', domain:'support', tools:'update_email, refund_payment'},
    {label:'Code Triage', ctx:'File: api/routes.py:142\nTypeError: NoneType has no attribute "id"\nStack: get_user() -> db.query(User).filter_by(email=req.email).first()', q:'Analyze the bug and suggest a fix.', domain:'code', tools:''},
    {label:'Security', ctx:'[ALERT] SSH brute-force: 847 failed attempts from 103.45.67.89\n[WARN] deploy-bot has stale API key (183 days)', q:'Identify urgent security actions.', domain:'security', tools:'block_ip, rotate_key'},
    {label:'Contradiction', ctx:'README.md: Python >= 3.8 required\npyproject.toml: requires-python = ">=3.11"\nCI: Python 3.11.7\nFAQ (outdated): Minimum Python 3.8', q:'Which Python version does this project require?', domain:'code', tools:''},
    {label:'RP Memory', ctx:'[Turn 1] Elara: I am a mage.\n[Turn 5] Elara: Actually I lied, I am a thief.\n[Turn 8] Assistant: Elara continued as a mage.', q:"What is Elara's real profession?", domain:'roleplay', tools:''},
    {label:'100K Log Stress', stress:true, q:'What is the attacker IP, active role, and updated email?', domain:'security', tools:'block_ip, update_email'}
  ]
};

function switchView(name) {
  ['workbench','sessions','api'].forEach(v => {
    const cap = v.charAt(0).toUpperCase() + v.slice(1);
    document.getElementById('view' + cap).classList.toggle('active', v === name);
    document.getElementById('nav' + cap).classList.toggle('active', v === name);
  });
  const titles = {
    workbench: currentLang === 'tr' ? 'Çalışma Alanı' : 'Workbench',
    sessions: currentLang === 'tr' ? 'Oturum Hafızası' : 'Session Memory',
    api: currentLang === 'tr' ? 'API ve MCP' : 'API & MCP'
  };
  document.getElementById('pageTitle').textContent = titles[name];
}

function toggleTheme() {
  const html = document.documentElement;
  const next = html.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
  html.setAttribute('data-theme', next);
  document.getElementById('themeLabel').textContent = next === 'dark'
    ? (currentLang === 'tr' ? 'Açık' : 'Light')
    : (currentLang === 'tr' ? 'Koyu' : 'Dark');
}

function toggleSettings() {
  const open = document.getElementById('settingsBar').classList.toggle('show');
  document.getElementById('settingsBtn').classList.toggle('active', open);
}

function onEngineChange() {
  const eng = document.getElementById('engineSelect').value;
  document.getElementById('headerMeta').textContent = eng === 'instant' ? 'Instant · 0 MB VRAM' : 'Deep LLM · Safe Pre-fold';
}

function renderExamples() {
  const c = document.getElementById('examples');
  c.innerHTML = '';
  (EXAMPLES[currentLang] || EXAMPLES.tr).forEach((ex, idx) => {
    const btn = document.createElement('button');
    btn.className = 'preset' + (ex.stress ? ' preset-stress' : '') + (idx === selectedExIdx ? ' active' : '');
    btn.textContent = ex.label;
    btn.onclick = () => selectExample(idx);
    c.appendChild(btn);
  });
}

function selectExample(idx) {
  selectedExIdx = idx;
  const ex = (EXAMPLES[currentLang] || EXAMPLES.tr)[idx];
  if (!ex) return;
  document.getElementById('contextArea').value = ex.stress ? buildStressLog() : ex.ctx;
  document.getElementById('queryInput').value = ex.q;
  document.getElementById('domainSelect').value = ex.domain;
  document.getElementById('toolsInput').value = ex.tools || '';
  updateInputStats();
  syncRawPayload();
  renderExamples();
}

function updateInputStats() {
  const len = document.getElementById('contextArea').value.length;
  const tok = Math.max(0, Math.round(len / 3.4));
  document.getElementById('inputStats').textContent = `${len.toLocaleString()} chars · ~${tok.toLocaleString()} tok`;
}

function syncRawPayload() {
  document.getElementById('rawPayloadArea').value = JSON.stringify({
    raw_context: document.getElementById('contextArea').value,
    query: document.getElementById('queryInput').value,
    domain: document.getElementById('domainSelect').value,
    tools: document.getElementById('toolsInput').value.split(',').map(s=>s.trim()).filter(Boolean),
    session_id: sessionId,
    engine: document.getElementById('engineSelect').value
  }, null, 2);
}

function setInputMode(mode) {
  inputMode = mode;
  document.getElementById('inModeForm').classList.toggle('active', mode === 'form');
  document.getElementById('inModeJson').classList.toggle('active', mode === 'json');
  document.getElementById('formInputWrap').style.display = mode === 'form' ? 'flex' : 'none';
  document.getElementById('jsonInputWrap').style.display = mode === 'json' ? 'flex' : 'none';
  if (mode === 'json') syncRawPayload();
}

function setOutputMode(mode) {
  outputMode = mode;
  document.getElementById('outModePreview').classList.toggle('active', mode === 'preview');
  document.getElementById('outModeJson').classList.toggle('active', mode === 'json');
  document.getElementById('copyBtn').style.display = lastRawJson ? 'inline-flex' : 'none';
  if (!lastRawJson) return;
  document.getElementById('outPreview').style.display = mode === 'preview' ? 'flex' : 'none';
  document.getElementById('outJson').style.display = mode === 'json' ? 'block' : 'none';
}

function toggleLang() {
  currentLang = currentLang === 'tr' ? 'en' : 'tr';
  document.getElementById('langLabel').textContent = currentLang.toUpperCase();
  document.querySelectorAll('[data-tr]').forEach(el => {
    el.textContent = el.getAttribute('data-' + currentLang) || el.textContent;
  });
  renderExamples();
  updateSessionUI();
}

function toggleSession() {
  if (sessionId && sessionId !== 'new') {
    fetch('/v1/sessions/' + sessionId, {method:'DELETE'}).catch(()=>{});
    sessionId = null;
    activeFacts = [];
    droppedFacts = [];
    turnResults = [];
  } else {
    sessionId = 'new';
    activeFacts = [];
    droppedFacts = [];
    turnResults = [];
  }
  updateSessionUI();
  updateStatePanel();
}

function updateSessionUI() {
  const btn = document.getElementById('sessionBtn');
  const txt = document.getElementById('sessionText');
  btn.classList.remove('session-on');
  if (sessionId && sessionId !== 'new') {
    txt.textContent = (currentLang === 'tr' ? 'Oturumu Bitir' : 'End Session') + ` (T${turnResults.length})`;
    btn.classList.add('session-on');
  } else if (sessionId === 'new') {
    txt.textContent = currentLang === 'tr' ? 'Oturum Aktif' : 'Session Active';
    btn.classList.add('session-on');
  } else {
    txt.textContent = currentLang === 'tr' ? 'Yeni Oturum' : 'New Session';
  }
  document.getElementById('navMemCount').textContent = activeFacts.length;
}

function updateStatePanel() {
  document.getElementById('activeCount').textContent = activeFacts.length;
  document.getElementById('droppedCount').textContent = droppedFacts.length;
  document.getElementById('turnCount').textContent = turnResults.length;
  document.getElementById('activeFacts').innerHTML = activeFacts.length
    ? activeFacts.map(f => `<div class="op add"><span class="op-tag">ADD</span><span>${esc(f)}</span></div>`).join('')
    : '<span class="meta-mono">—</span>';
  document.getElementById('droppedFacts').innerHTML = droppedFacts.length
    ? droppedFacts.map(f => `<div class="op drop"><span class="op-tag">DROP</span><span style="text-decoration:line-through;opacity:.75">${esc(f)}</span></div>`).join('')
    : '<span class="meta-mono">—</span>';
  document.getElementById('turnHistory').innerHTML = turnResults.length
    ? turnResults.map((t, i) => `<div class="op" style="border:1px solid var(--border)"><span class="op-tag">#${i+1}</span><span style="flex:1">${esc(t.query)}</span><span class="badge badge-${t.decision.route}">${t.decision.route}</span></div>`).join('')
    : '<span class="meta-mono">—</span>';
}

function showError(msg) {
  const el = document.getElementById('errorBanner');
  if (!msg) { el.classList.remove('show'); el.textContent = ''; return; }
  el.textContent = msg;
  el.classList.add('show');
}

async function runStateFold() {
  showError('');
  let body;
  if (inputMode === 'json') {
    try { body = JSON.parse(document.getElementById('rawPayloadArea').value); }
    catch (e) { showError('Geçersiz JSON: ' + e.message); return; }
  } else {
    const ctx = document.getElementById('contextArea').value.trim();
    const q = document.getElementById('queryInput').value.trim();
    if (!ctx || !q) {
      showError(currentLang === 'tr' ? 'Bağlam ve soru alanları boş olamaz.' : 'Context and query are required.');
      return;
    }
    body = {
      raw_context: ctx,
      query: q,
      domain: document.getElementById('domainSelect').value,
      tools: document.getElementById('toolsInput').value.split(',').map(s=>s.trim()).filter(Boolean),
      session_id: sessionId,
      engine: document.getElementById('engineSelect').value
    };
  }

  const btn = document.getElementById('runBtn');
  btn.disabled = true;
  document.getElementById('outMeta').textContent = currentLang === 'tr' ? 'İşleniyor…' : 'Folding…';

  try {
    const resp = await fetch('/v1/statefold', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(body)
    });
    if (!resp.ok) throw new Error(await resp.text());
    const data = await resp.json();
    lastRawJson = data;

    if (data.session_id) {
      sessionId = data.session_id;
      if (data.active_facts) activeFacts = data.active_facts;
      if (data.dropped_facts) droppedFacts = data.dropped_facts;
    }
    turnResults.push({query: body.query, decision: data.output.decision, latency_ms: data.latency_ms});

    renderResult(data);
    updateSessionUI();
    updateStatePanel();
  } catch (e) {
    showError(e.message || 'Sunucu hatası');
    document.getElementById('outMeta').textContent = 'Error';
  } finally {
    btn.disabled = false;
  }
}

function renderResult(data) {
  document.getElementById('outEmpty').style.display = 'none';
  setOutputMode(outputMode);

  const out = data.output;
  const dec = out.decision;

  document.getElementById('outMeta').textContent = `${data.engine} · ${data.latency_ms.toFixed(1)}ms`;
  document.getElementById('headerMeta').textContent = `${data.engine === 'instant' ? 'Instant · 0 MB VRAM' : 'Deep LLM'} · ${data.latency_ms.toFixed(1)}ms · ${data.compression_ratio}x`;

  const badge = document.getElementById('routeBadge');
  badge.textContent = dec.route;
  badge.className = 'badge badge-' + dec.route;

  const toolStr = dec.tool ? (Object.keys(dec.args || {}).length ? `${dec.tool}(${JSON.stringify(dec.args)})` : dec.tool) : '';
  document.getElementById('toolInfo').textContent = toolStr;
  document.getElementById('latencyText').textContent = `${data.latency_ms.toFixed(1)}ms`;
  document.getElementById('ratioText').textContent = `${data.compression_ratio}x`;
  document.getElementById('confText').textContent = (dec.confidence * 100).toFixed(0) + '%';
  document.getElementById('tokDelta').textContent = `${data.raw_tokens.toLocaleString()} → ${data.fold_tokens.toLocaleString()} tok`;

  const opsWrap = document.getElementById('opsWrap');
  const opsDiv = document.getElementById('stateOps');
  document.getElementById('opsCount').textContent = out.state.length;
  if (out.state.length) {
    opsWrap.style.display = 'flex';
    opsDiv.innerHTML = out.state.map(op => `<div class="op ${op.op.toLowerCase()}"><span class="op-tag">${op.op}</span><span>${esc(op.fact)}</span></div>`).join('');
  } else {
    opsWrap.style.display = 'none';
    opsDiv.innerHTML = '';
  }

  document.getElementById('foldContent').textContent = out.fold;
  document.getElementById('outJson').innerHTML = syntaxHighlight(JSON.stringify(data, null, 2));
}

function copyJson() {
  if (!lastRawJson) return;
  navigator.clipboard.writeText(JSON.stringify(lastRawJson, null, 2));
  const t = document.getElementById('copyBtnText');
  const prev = t.textContent;
  t.textContent = currentLang === 'tr' ? 'Kopyalandı' : 'Copied';
  setTimeout(() => { t.textContent = prev; }, 1200);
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
  } else if (e.key === 'Escape') {
    document.getElementById('settingsBar').classList.remove('show');
    document.getElementById('settingsBtn').classList.remove('active');
  }
});

renderExamples();
selectExample(0);
updateSessionUI();
</script>
</body>
</html>"""
