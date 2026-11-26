"""StateFold Studio v2.1 — OpenRouter-inspired Full-Screen UI (Default Dark Palette)."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>StateFold — Context Folding &amp; Routing Engine</title>
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#070708;
  --bg-elev:#0c0c0e;
  --bg-card:#111114;
  --bg-hover:#17171b;
  --bg-input:#09090b;
  --border:#1f1f24;
  --border-strong:#2b2b33;
  --fg:#ffffff;
  --fg2:#a1a1aa;
  --fg3:#71717a;
  --accent:#2F71E3;
  --accent-hover:#2560c7;
  --accent-soft:rgba(47,113,227,0.14);
  --green:#22c55e;
  --green-soft:rgba(34,197,94,0.12);
  --red:#ef4444;
  --red-soft:rgba(239,68,68,0.12);
  --amber:#f59e0b;
  --amber-soft:rgba(245,158,11,0.12);
  --radius:10px;
  --radius-sm:7px;
  --mono:'Cascadia Code','JetBrains Mono','Fira Code',ui-monospace,SFMono-Regular,Menlo,monospace;
}
html,body{
  height:100%;
  background:var(--bg);
  color:var(--fg);
  font-family:-apple-system,BlinkMacSystemFont,'Inter','Segoe UI',Roboto,sans-serif;
  font-size:13.5px;
  line-height:1.5;
  -webkit-font-smoothing:antialiased;
}
button,input,textarea,select{font-family:inherit;color:inherit}

/* Full-screen shell */
.app{
  min-height:100vh;
  width:100%;
  display:flex;
  flex-direction:column;
}

/* Top Navbar */
.topbar{
  height:52px;
  width:100%;
  padding:0 24px;
  border-bottom:1px solid var(--border);
  background:var(--bg);
  display:flex;
  align-items:center;
  justify-content:space-between;
  position:sticky;
  top:0;
  z-index:30;
}
.brand{
  display:flex;
  align-items:center;
  gap:10px;
  font-weight:600;
  font-size:14px;
}
.brand-mark{
  width:26px;height:26px;
  border-radius:7px;
  background:var(--accent-soft);
  border:1px solid rgba(47,113,227,0.35);
  color:var(--accent);
  display:flex;align-items:center;justify-content:center;
}
.brand-sep{color:var(--fg3);font-weight:400}
.brand-sub{color:var(--fg2);font-weight:500;font-size:13px}
.status-dot{
  width:7px;height:7px;border-radius:50%;
  background:var(--green);
  box-shadow:0 0 8px rgba(34,197,94,0.6);
}
.topbar-right{display:flex;align-items:center;gap:8px}

/* Pills & Buttons */
.btn-pill{
  height:32px;
  padding:0 12px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-elev);
  color:var(--fg2);
  font-size:12.5px;
  font-weight:500;
  display:inline-flex;
  align-items:center;
  gap:6px;
  cursor:pointer;
  transition:all .15s ease;
}
.btn-pill:hover{border-color:var(--border-strong);color:var(--fg);background:var(--bg-hover)}
.btn-pill.active{border-color:var(--accent);color:var(--fg);background:var(--accent-soft)}
.btn-pill.session-on{border-color:rgba(34,197,94,0.45);color:var(--green);background:var(--green-soft)}

.btn-primary{
  height:36px;
  padding:0 18px;
  border-radius:8px;
  border:none;
  background:var(--accent);
  color:#fff;
  font-size:13px;
  font-weight:600;
  display:inline-flex;
  align-items:center;
  gap:7px;
  cursor:pointer;
  transition:background .15s ease;
}
.btn-primary:hover{background:var(--accent-hover)}
.btn-primary:disabled{opacity:.55;cursor:wait}
.spin{animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}

/* Page Container (Full-width responsive) */
.page-wrap{
  flex:1;
  width:100%;
  padding:20px 24px 28px;
  display:flex;
  flex-direction:column;
  gap:18px;
}

/* Hero / Model Header (OpenRouter style) */
.hero{
  display:flex;
  flex-direction:column;
  gap:14px;
  padding-bottom:18px;
  border-bottom:1px solid var(--border);
}
.hero-top{
  display:flex;
  align-items:flex-start;
  justify-content:space-between;
  gap:16px;
  flex-wrap:wrap;
}
.hero-title-row{
  display:flex;
  align-items:center;
  gap:10px;
}
.hero-title{font-size:21px;font-weight:700;letter-spacing:-0.02em}
.hero-slug{
  font-family:var(--mono);
  font-size:12px;
  color:var(--fg3);
  margin-top:2px;
  display:flex;align-items:center;gap:8px;
}
.hero-desc{
  color:var(--fg2);
  font-size:13.5px;
  max-width:860px;
  line-height:1.55;
}
.stat-strip{
  display:grid;
  grid-template-columns:repeat(4,minmax(150px,1fr));
  gap:10px;
}
@media(max-width:900px){.stat-strip{grid-template-columns:repeat(2,1fr)}}
.stat-card{
  background:var(--bg-elev);
  border:1px solid var(--border);
  border-radius:var(--radius);
  padding:11px 14px;
  display:flex;
  flex-direction:column;
  gap:4px;
}
.stat-label{font-size:11.5px;color:var(--fg3);display:flex;align-items:center;gap:6px}
.stat-val{font-size:16px;font-weight:600;color:var(--fg);font-variant-numeric:tabular-nums}

/* Main Workspace: Left Sidebar + Right Content */
.workspace{
  flex:1;
  display:grid;
  grid-template-columns:200px minmax(0,1fr);
  gap:20px;
  align-items:start;
}
@media(max-width:960px){.workspace{grid-template-columns:1fr}}

/* Left Sidebar Nav */
.sidenav{
  display:flex;
  flex-direction:column;
  gap:2px;
  position:sticky;
  top:70px;
}
.nav-item{
  height:36px;
  padding:0 12px;
  border-radius:8px;
  border:none;
  background:transparent;
  color:var(--fg2);
  font-size:13px;
  font-weight:500;
  display:flex;
  align-items:center;
  gap:9px;
  cursor:pointer;
  text-align:left;
  transition:all .15s ease;
}
.nav-item:hover{background:var(--bg-hover);color:var(--fg)}
.nav-item.active{
  background:var(--accent-soft);
  color:var(--accent);
  border-left:2px solid var(--accent);
}
.nav-badge{
  margin-left:auto;
  font-size:11px;
  padding:1px 6px;
  border-radius:999px;
  background:var(--bg-card);
  border:1px solid var(--border);
  color:var(--fg3);
}

/* Content Views */
.view-pane{display:none;flex-direction:column;gap:14px;min-width:0}
.view-pane.active{display:flex}

.section-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  flex-wrap:wrap;
}
.section-title{
  display:flex;align-items:center;gap:8px;
  font-size:15px;font-weight:600;
}

/* Scenario Tabs (OpenRouter style: small domain tag + title) */
.scenario-bar{
  display:flex;
  align-items:center;
  gap:8px;
  flex-wrap:wrap;
}
.scenario-tab{
  height:32px;
  padding:0 12px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-elev);
  color:var(--fg2);
  font-size:12.5px;
  display:inline-flex;
  align-items:center;
  gap:7px;
  cursor:pointer;
  transition:all .15s ease;
}
.scenario-tab:hover{border-color:var(--border-strong);color:var(--fg)}
.scenario-tab.active{
  border-color:var(--accent);
  background:var(--accent-soft);
  color:var(--fg);
}
.tag-mini{
  font-family:var(--mono);
  font-size:10.5px;
  padding:1px 5px;
  border-radius:4px;
  background:var(--bg-card);
  border:1px solid var(--border);
  color:var(--fg3);
}
.scenario-tab.active .tag-mini{
  border-color:rgba(47,113,227,0.4);
  color:var(--accent);
}

/* Settings Drawer */
.settings-drawer{
  display:none;
  background:var(--bg-elev);
  border:1px solid var(--border);
  border-radius:var(--radius);
  padding:14px 16px;
  gap:14px;
  flex-wrap:wrap;
}
.settings-drawer.show{display:flex}
.field-col{display:flex;flex-direction:column;gap:5px;min-width:180px;flex:1}
.field-label{font-size:11.5px;color:var(--fg3);font-weight:500}
.field-ctrl{
  height:34px;
  padding:0 10px;
  border-radius:7px;
  border:1px solid var(--border);
  background:var(--bg-input);
  color:var(--fg);
  font-size:13px;
  outline:none;
}
.field-ctrl:focus{border-color:var(--accent)}

/* Playground Split Card */
.playground-card{
  background:var(--bg-elev);
  border:1px solid var(--border);
  border-radius:12px;
  display:grid;
  grid-template-columns:minmax(0,1.15fr) minmax(0,0.85fr);
  overflow:hidden;
}
@media(max-width:1100px){.playground-card{grid-template-columns:1fr}}

.pg-col{
  padding:16px 18px;
  display:flex;
  flex-direction:column;
  gap:12px;
  min-width:0;
}
.pg-col.left{border-right:1px solid var(--border)}
@media(max-width:1100px){.pg-col.left{border-right:none;border-bottom:1px solid var(--border)}}

.seg-bar{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
}
.seg-group{
  display:inline-flex;
  background:var(--bg-input);
  border:1px solid var(--border);
  border-radius:8px;
  padding:2px;
}
.seg-btn{
  height:26px;
  padding:0 10px;
  border:none;
  border-radius:6px;
  background:transparent;
  color:var(--fg3);
  font-size:12px;
  font-weight:500;
  display:inline-flex;align-items:center;gap:5px;
  cursor:pointer;
}
.seg-btn.active{background:var(--bg-card);color:var(--fg);border:1px solid var(--border-strong)}

.pg-textarea{
  width:100%;
  min-height:170px;
  padding:12px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-input);
  color:var(--fg);
  font-size:13.5px;
  line-height:1.55;
  resize:vertical;
  outline:none;
}
.pg-textarea:focus{border-color:var(--accent)}
.pg-input{
  width:100%;
  height:40px;
  padding:0 12px;
  border-radius:8px;
  border:1px solid var(--border);
  background:var(--bg-input);
  color:var(--fg);
  font-size:13.5px;
  outline:none;
}
.pg-input:focus{border-color:var(--accent)}

.pg-footer{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  margin-top:auto;
  padding-top:4px;
}
.status-text{font-size:12px;color:var(--fg3);display:flex;align-items:center;gap:6px}

/* Right Output Pane */
.out-meta{
  display:flex;
  align-items:center;
  gap:10px;
  font-size:12px;
  color:var(--fg3);
  font-family:var(--mono);
}
.route-box{
  background:var(--bg-input);
  border:1px solid var(--border);
  border-radius:9px;
  padding:12px 14px;
  display:flex;
  flex-direction:column;
  gap:8px;
}
.route-top{display:flex;align-items:center;justify-content:space-between;gap:8px}
.route-name{font-size:15px;font-weight:700;display:flex;align-items:center;gap:7px}
.badge{
  font-size:11px;font-weight:600;padding:2px 8px;border-radius:999px;
}
.badge-big_llm{background:var(--accent-soft);color:var(--accent)}
.badge-local_action{background:var(--green-soft);color:var(--green)}
.badge-abort{background:var(--red-soft);color:var(--red)}

.conf-bar-bg{
  width:100%;height:6px;border-radius:999px;background:var(--bg-hover);overflow:hidden;
}
.conf-bar-fill{
  height:100%;border-radius:999px;background:var(--accent);transition:width .35s ease;
}

.sub-block{display:flex;flex-direction:column;gap:6px}
.sub-label{
  font-size:11.5px;font-weight:600;color:var(--fg3);
  text-transform:uppercase;letter-spacing:.04em;
  display:flex;align-items:center;justify-content:space-between;
}
.fold-box{
  background:var(--bg-input);
  border:1px solid var(--border);
  border-radius:8px;
  padding:11px 13px;
  font-size:13.5px;
  line-height:1.6;
  color:var(--fg2);
  white-space:pre-wrap;
  word-break:break-word;
  overflow-wrap:anywhere;
}
.ops-list{display:flex;flex-direction:column;gap:5px}
.op-row{
  display:flex;align-items:flex-start;gap:8px;
  padding:7px 10px;
  border-radius:7px;
  font-size:12.5px;
  line-height:1.45;
  word-break:break-word;
  overflow-wrap:anywhere;
}
.op-row.add{background:var(--green-soft);color:#dcfce7;border:1px solid rgba(34,197,94,0.2)}
.op-row.drop{background:var(--red-soft);color:#fee2e2;border:1px solid rgba(239,68,68,0.2)}
.op-tag{
  font-family:var(--mono);font-size:10.5px;font-weight:700;
  padding:1px 6px;border-radius:4px;flex-shrink:0;margin-top:1px;
}
.op-row.add .op-tag{background:rgba(34,197,94,0.25);color:var(--green)}
.op-row.drop .op-tag{background:rgba(239,68,68,0.25);color:var(--red)}

/* JSON Code Block — STRICT WORD WRAP (NO HORIZONTAL OVERFLOW) */
.json-pre{
  background:var(--bg-input);
  border:1px solid var(--border);
  border-radius:8px;
  padding:12px 14px;
  font-family:var(--mono);
  font-size:12px;
  line-height:1.6;
  color:var(--fg2);
  white-space:pre-wrap;
  word-break:break-word;
  overflow-wrap:anywhere;
  max-height:460px;
  overflow-y:auto;
}
.json-key{color:#7dd3fc}
.json-str{color:#86efac}
.json-num{color:#fbbf24}
.json-bool{color:#c084fc}
.json-null{color:#f87171}

/* Session / Secondary Cards */
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:900px){.two-col{grid-template-columns:1fr}}
.card{
  background:var(--bg-elev);
  border:1px solid var(--border);
  border-radius:var(--radius);
  padding:14px 16px;
  display:flex;flex-direction:column;gap:10px;
  min-width:0;
}
.empty-msg{font-size:12.5px;color:var(--fg3);padding:14px 0;text-align:center}

/* Table (Providers / Benchmark comparison) */
.data-table{
  width:100%;border-collapse:collapse;font-size:13px;
}
.data-table th{
  text-align:left;padding:10px 12px;
  border-bottom:1px solid var(--border);
  color:var(--fg3);font-weight:500;font-size:12px;
}
.data-table td{
  padding:10px 12px;border-bottom:1px solid var(--border);color:var(--fg2);
}
.data-table tr:last-child td{border-bottom:none}
.icon-svg{display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
</style>
</head>
<body>
<div class="app">
  <!-- Top Navbar -->
  <header class="topbar">
    <div class="brand">
      <div class="brand-mark" id="logoIcon"></div>
      <span>StateFold</span>
      <span class="brand-sep">/</span>
      <span class="brand-sub">Studio v0.2</span>
      <span class="status-dot" title="Online"></span>
    </div>
    <div class="topbar-right">
      <button class="btn-pill" id="sessionIndicator" onclick="toggleSessionInfo()">
        <span class="icon-svg" id="icoLink"></span>
        <span id="sessionText">Oturum yok</span>
      </button>
      <button class="btn-pill" onclick="startNewSession()">
        <span class="icon-svg" id="icoPlus"></span>
        <span data-tr="Yeni Oturum" data-en="New Session">Yeni Oturum</span>
      </button>
      <button class="btn-pill" id="langBtn" onclick="toggleLang()">
        <span class="icon-svg" id="icoGlobe"></span>
        <span id="langLabel">TR</span>
      </button>
      <button class="btn-pill" id="settingsBtn" onclick="toggleSettings()">
        <span class="icon-svg" id="icoSettings"></span>
        <span data-tr="Ayarlar" data-en="Settings">Ayarlar</span>
      </button>
    </div>
  </header>

  <main class="page-wrap">
    <!-- Hero Header -->
    <section class="hero">
      <div class="hero-top">
        <div>
          <div class="hero-title-row">
            <h1 class="hero-title">StateFold: Context Folding &amp; Routing Engine</h1>
          </div>
          <div class="hero-slug">
            <span>statefold/dripfore-turboX</span>
            <span>·</span>
            <span data-tr="Tek geçişte durum takibi, çelişki çözümü ve yönlendirme" data-en="Single-pass state tracking, contradiction resolution & routing">Tek geçişte durum takibi, çelişki çözümü ve yönlendirme</span>
          </div>
        </div>
      </div>
      <p class="hero-desc" data-tr="Ham bağlamı okur, eskimiş/çelişen bilgileri DROP edip yenilerini ADD yapar, çelişkisiz bir özet (fold) üretir ve sonraki adımı (local_action / big_llm / abort) belirler." data-en="Reads raw context, DROPs outdated/conflicting facts, ADDs current state, folds into a contradiction-free summary, and routes the next step (local_action / big_llm / abort).">
        Ham bağlamı okur, eskimiş/çelişen bilgileri DROP edip yenilerini ADD yapar, çelişkisiz bir özet (fold) üretir ve sonraki adımı (local_action / big_llm / abort) belirler.
      </p>
      <div class="stat-strip">
        <div class="stat-card">
          <div class="stat-label"><span class="icon-svg" id="icoCpu"></span> <span data-tr="Aktif Backend" data-en="Active Backend">Aktif Backend</span></div>
          <div class="stat-val" id="statBackend">dripfore-turboX</div>
        </div>
        <div class="stat-card">
          <div class="stat-label"><span class="icon-svg" id="icoZap"></span> <span data-tr="Sıkıştırma" data-en="Compression">Sıkıştırma</span></div>
          <div class="stat-val" id="statComp">-</div>
        </div>
        <div class="stat-card">
          <div class="stat-label"><span class="icon-svg" id="icoClock"></span> <span data-tr="Son Gecikme" data-en="Last Latency">Son Gecikme</span></div>
          <div class="stat-val" id="statLat">-</div>
        </div>
        <div class="stat-card">
          <div class="stat-label"><span class="icon-svg" id="icoLayers"></span> <span data-tr="Oturum Durumu" data-en="Session State">Oturum Durumu</span></div>
          <div class="stat-val" id="statFacts">0 fact / 0 tur</div>
        </div>
      </div>
    </section>

    <!-- Workspace: Sidebar + View -->
    <div class="workspace">
      <nav class="sidenav">
        <button class="nav-item active" data-view="playground" onclick="switchView('playground', this)">
          <span class="icon-svg" id="navPlay"></span>
          <span>Playground</span>
        </button>
        <button class="nav-item" data-view="memory" onclick="switchView('memory', this)">
          <span class="icon-svg" id="navMem"></span>
          <span data-tr="Hafıza &amp; Turlar" data-en="Memory &amp; Turns">Hafıza &amp; Turlar</span>
          <span class="nav-badge" id="navMemCount">0</span>
        </button>
        <button class="nav-item" data-view="compare" onclick="switchView('compare', this)">
          <span class="icon-svg" id="navComp"></span>
          <span data-tr="RAG Farkı" data-en="vs RAG">RAG Farkı</span>
        </button>
        <button class="nav-item" data-view="api" onclick="switchView('api', this)">
          <span class="icon-svg" id="navApi"></span>
          <span>API &amp; Schema</span>
        </button>
      </nav>

      <!-- VIEW 1: Playground -->
      <div class="view-pane active" id="view-playground">
        <div class="section-head">
          <div class="section-title">
            <span class="icon-svg" id="secPlayIcon"></span>
            <span>Playground</span>
          </div>
          <div class="scenario-bar" id="examples"></div>
        </div>

        <!-- Settings Drawer -->
        <div class="settings-drawer" id="settingsPanel">
          <div class="field-col">
            <label class="field-label" data-tr="Alan (Domain)" data-en="Domain">Alan (Domain)</label>
            <select class="field-ctrl" id="domainSelect">
              <option value="general">general</option>
              <option value="support">support</option>
              <option value="code">code</option>
              <option value="security">security</option>
              <option value="finance">finance</option>
              <option value="roleplay">roleplay</option>
              <option value="chat">chat</option>
              <option value="math_logic">math_logic</option>
              <option value="devops_infra">devops_infra</option>
              <option value="erp_crm_hr">erp_crm_hr</option>
              <option value="edge_iot">edge_iot</option>
              <option value="document">document</option>
            </select>
          </div>
          <div class="field-col" style="flex:2">
            <label class="field-label" data-tr="Araçlar (virgülle ayır)" data-en="Tools (comma-separated)">Araçlar (virgülle ayır)</label>
            <input class="field-ctrl" type="text" id="toolsInput" placeholder="update_email, refund_payment">
          </div>
        </div>

        <!-- Split Playground Card -->
        <div class="playground-card">
          <!-- Left: Input -->
          <div class="pg-col left">
            <div class="seg-bar">
              <div class="seg-group">
                <button class="seg-btn active" id="inModeForm" onclick="setInputMode('form')">Form</button>
                <button class="seg-btn" id="inModeJson" onclick="setInputMode('json')">{ } JSON</button>
              </div>
              <span style="font-size:12px;color:var(--fg3)" id="inputHint">raw_context + query</span>
            </div>

            <div id="formInputWrap" style="display:flex;flex-direction:column;gap:10px;flex:1">
              <div style="display:flex;flex-direction:column;gap:5px">
                <label class="field-label" data-tr="Bağlam (State / Context)" data-en="Context (State)">Bağlam (State / Context)</label>
                <textarea class="pg-textarea" id="contextArea" placeholder="Ham bağlamı veya konuşma logunu buraya yaz..."></textarea>
              </div>
              <div style="display:flex;flex-direction:column;gap:5px">
                <label class="field-label" data-tr="Soru (Query)" data-en="Query">Soru (Query)</label>
                <input class="pg-input" id="queryInput" type="text" placeholder="Bu bağlamla ilgili ne yapılsın?">
              </div>
            </div>

            <div id="jsonInputWrap" style="display:none;flex:1">
              <textarea class="pg-textarea" id="rawPayloadArea" style="height:245px;font-family:var(--mono);font-size:12px"></textarea>
            </div>

            <div class="pg-footer">
              <div class="status-text" id="statusBar">
                <span data-tr="Hazır" data-en="Ready">Hazır</span>
              </div>
              <button class="btn-primary" id="runBtn" onclick="runStateFold()">
                <span class="icon-svg" id="runBtnIcon"></span>
                <span data-tr="Çalıştır" data-en="Run StateFold">Çalıştır</span>
              </button>
            </div>
          </div>

          <!-- Right: Answer / Preview & JSON -->
          <div class="pg-col right">
            <div class="seg-bar">
              <div class="out-meta" id="outMeta">
                <span>-- ms</span>
                <span>·</span>
                <span>-- tok</span>
              </div>
              <div class="seg-group">
                <button class="seg-btn active" id="outModePreview" onclick="setOutputMode('preview')">Preview</button>
                <button class="seg-btn" id="outModeJson" onclick="setOutputMode('json')">{ } JSON</button>
              </div>
            </div>

            <div id="outEmpty" class="empty-msg" style="margin:auto 0" data-tr="Çıktıyı görmek için soldan bir senaryo seçip Çalıştır'a bas." data-en="Select a scenario on the left and press Run.">
              Çıktıyı görmek için soldan bir senaryo seçip Çalıştır'a bas.
            </div>

            <div id="outPreview" style="display:none;flex-direction:column;gap:12px">
              <!-- Route & Confidence -->
              <div class="route-box">
                <div class="route-top">
                  <div class="route-name">
                    <span style="color:var(--fg3);font-weight:500;font-size:12px" data-tr="Karar:" data-en="Route:">Karar:</span>
                    <span id="routeText">-</span>
                  </div>
                  <span class="badge" id="routeBadge">-</span>
                </div>
                <div class="conf-bar-bg"><div class="conf-bar-fill" id="confFill" style="width:0%"></div></div>
                <div style="display:flex;justify-content:space-between;font-size:11.5px;color:var(--fg3)">
                  <span id="toolInfo">tool: none</span>
                  <span id="confText">Confidence 0%</span>
                </div>
              </div>

              <!-- State Ops -->
              <div class="sub-block">
                <div class="sub-label">
                  <span data-tr="Hafıza Güncellemesi (ADD / DROP)" data-en="State Operations (ADD / DROP)">Hafıza Güncellemesi (ADD / DROP)</span>
                  <span id="opsCount">0</span>
                </div>
                <div class="ops-list" id="stateOps"></div>
              </div>

              <!-- Fold -->
              <div class="sub-block">
                <div class="sub-label" data-tr="Çelişkisiz Özet (Fold)" data-en="Contradiction-Free Fold">Çelişkisiz Özet (Fold)</div>
                <div class="fold-box" id="foldContent"></div>
              </div>
            </div>

            <div id="outJson" style="display:none;flex-direction:column;gap:8px">
              <div class="sub-label">
                <span>Response JSON</span>
                <button class="btn-pill" style="height:24px;padding:0 9px;font-size:11px" onclick="copyJson()">
                  <span class="icon-svg" id="icoCopy"></span>
                  <span data-tr="Kopyala" data-en="Copy">Kopyala</span>
                </button>
              </div>
              <pre class="json-pre" id="jsonBody"></pre>
            </div>
          </div>
        </div>
      </div>

      <!-- VIEW 2: Memory & Turns -->
      <div class="view-pane" id="view-memory">
        <div class="section-head">
          <div class="section-title">
            <span class="icon-svg" id="secMemIcon"></span>
            <span data-tr="Multi-Turn Oturum Hafızası" data-en="Multi-Turn Session Memory">Multi-Turn Oturum Hafızası</span>
          </div>
          <button class="btn-pill" onclick="startNewSession()">
            <span data-tr="Oturumu Sıfırla / Yeni Başlat" data-en="Reset / Start New Session">Oturumu Sıfırla / Yeni Başlat</span>
          </button>
        </div>
        <div class="two-col">
          <div class="card">
            <div class="sub-label">
              <span data-tr="Aktif Durum (Active Facts)" data-en="Active Facts">Aktif Durum (Active Facts)</span>
              <span id="activeCount">0</span>
            </div>
            <div class="ops-list" id="activeFacts">
              <div class="empty-msg" data-tr="Henüz aktif bilgi yok." data-en="No active facts yet.">Henüz aktif bilgi yok.</div>
            </div>
          </div>
          <div class="card">
            <div class="sub-label">
              <span data-tr="Düşürülenler (Dropped Facts)" data-en="Dropped Facts">Düşürülenler (Dropped Facts)</span>
              <span id="droppedCount">0</span>
            </div>
            <div class="ops-list" id="droppedFacts">
              <div class="empty-msg" data-tr="Düşürülen bilgi yok." data-en="No dropped facts.">Düşürülen bilgi yok.</div>
            </div>
          </div>
        </div>
        <div class="card">
          <div class="sub-label">
            <span data-tr="Tur Geçmişi" data-en="Turn History">Tur Geçmişi</span>
            <span id="turnCount">0</span>
          </div>
          <div class="ops-list" id="turnHistory">
            <div class="empty-msg" data-tr="Henüz tur çalıştırılmadı." data-en="No turns run yet.">Henüz tur çalıştırılmadı.</div>
          </div>
        </div>
      </div>

      <!-- VIEW 3: vs RAG Comparison -->
      <div class="view-pane" id="view-compare">
        <div class="section-head">
          <div class="section-title">
            <span class="icon-svg" id="secCompIcon"></span>
            <span data-tr="StateFold vs Klasik RAG Pipeline" data-en="StateFold vs Classic RAG Pipeline">StateFold vs Klasik RAG Pipeline</span>
          </div>
        </div>
        <div class="card" style="padding:0;overflow:hidden">
          <table class="data-table">
            <thead>
              <tr>
                <th data-tr="Özellik" data-en="Capability">Özellik</th>
                <th>RAG (Embed + VectorDB + Rerank)</th>
                <th>StateFold</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td data-tr="Servis Sayısı" data-en="Services Required">Servis Sayısı</td>
                <td>4 ayrı servis + orchestration</td>
                <td style="color:var(--green);font-weight:600">Tek endpoint (/v1/statefold)</td>
              </tr>
              <tr>
                <td data-tr="Çelişki Çözümü" data-en="Contradiction Resolution">Çelişki Çözümü</td>
                <td style="color:var(--red)">Yok — eski ve yeni bilgiyi aynı anda getirir</td>
                <td style="color:var(--green);font-weight:600">DROP / ADD ile eskiyi eler, yeniyi tutar</td>
              </tr>
              <tr>
                <td data-tr="Multi-Turn Hafıza" data-en="Multi-Turn State">Multi-Turn Hafıza</td>
                <td>Her turda sıfırdan benzerlik araması</td>
                <td style="color:var(--green);font-weight:600">Kümülatif session state</td>
              </tr>
              <tr>
                <td data-tr="Yönlendirme" data-en="Routing">Yönlendirme</td>
                <td>Yok — her şeyi büyük LLM'e atar</td>
                <td style="color:var(--green);font-weight:600">local_action / big_llm / abort</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- VIEW 4: API & Schema -->
      <div class="view-pane" id="view-api">
        <div class="section-head">
          <div class="section-title">
            <span class="icon-svg" id="secApiIcon"></span>
            <span>API &amp; OpenAI Proxy</span>
          </div>
        </div>
        <div class="card">
          <div class="sub-label">POST /v1/statefold</div>
          <pre class="json-pre">curl -X POST http://127.0.0.1:7870/v1/statefold \
  -H "Content-Type: application/json" \
  -d '{
    "raw_context": "...",
    "query": "...",
    "domain": "support",
    "session_id": "new"
  }'</pre>
        </div>
      </div>
    </div>
  </main>
</div>

<script>
// ── Crisp Lucide-style SVG Icon Registry (zero emojis) ──
const ICONS = {
  layers: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
  link: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
  plus: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>',
  globe: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
  settings: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>',
  cpu: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><line x1="9" y1="1" x2="9" y2="4"/><line x1="15" y1="1" x2="15" y2="4"/><line x1="9" y1="20" x2="9" y2="23"/><line x1="15" y1="20" x2="15" y2="23"/><line x1="20" y1="9" x2="23" y2="9"/><line x1="20" y1="14" x2="23" y2="14"/><line x1="1" y1="9" x2="4" y2="9"/><line x1="1" y1="14" x2="4" y2="14"/></svg>',
  zap: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
  clock: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
  play: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"/></svg>',
  db: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>',
  gitCompare: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="18" r="3"/><circle cx="6" cy="6" r="3"/><path d="M13 6h3a2 2 0 0 1 2 2v7"/><path d="M11 18H8a2 2 0 0 1-2-2V9"/></svg>',
  code: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>',
  copy: '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>',
  loader: '<svg class="spin" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="2" x2="12" y2="6"/><line x1="12" y1="18" x2="12" y2="22"/><line x1="4.93" y1="4.93" x2="7.76" y2="7.76"/><line x1="16.24" y1="16.24" x2="19.07" y2="19.07"/><line x1="2" y1="12" x2="6" y2="12"/><line x1="18" y1="12" x2="22" y2="12"/><line x1="4.93" y1="19.07" x2="7.76" y2="16.24"/><line x1="16.24" y1="7.76" x2="19.07" y2="4.93"/></svg>'
};

function mountIcons() {
  const map = {
    logoIcon: 'layers', icoLink: 'link', icoPlus: 'plus', icoGlobe: 'globe',
    icoSettings: 'settings', icoCpu: 'cpu', icoZap: 'zap', icoClock: 'clock',
    icoLayers: 'layers', navPlay: 'play', navMem: 'db', navComp: 'gitCompare',
    navApi: 'code', secPlayIcon: 'play', secMemIcon: 'db', secCompIcon: 'gitCompare',
    secApiIcon: 'code', runBtnIcon: 'play', icoCopy: 'copy'
  };
  Object.entries(map).forEach(([id, key]) => {
    const el = document.getElementById(id);
    if (el) el.innerHTML = ICONS[key];
  });
}

// ── State ──
let currentLang = 'tr';
let sessionId = null;
let activeFacts = [];
let droppedFacts = [];
let turnResults = [];
let lastRawJson = null;
let inputMode = 'form';
let outputMode = 'preview';
let selectedExIdx = 0;

const EXAMPLES = {
  tr: [
    {tag:'support', label:'Müşteri Desteği', ctx:'[09:12] Müşteri: Geçen ay faturamda 2 kez 149$ kesilmiş (#INV-8821).\n[09:14] Müşteri: Hesap e-postam artık ali@eskifirma.com değil, ali@yenifirma.com.', q:'E-postayı güncelle ve çift ücret iadesini yönlendir.', domain:'support', tools:'update_email, refund_payment'},
    {tag:'code', label:'Kod Hatası', ctx:'File: api/routes.py:142\nTypeError: NoneType has no attribute "id"\nStack: get_user() -> db.query(User).filter_by(email=req.email).first()\nReq: POST /api/users/profile {"email":"test@x.com"}', q:'Hatayı analiz et ve düzeltme öner.', domain:'code', tools:''},
    {tag:'security', label:'Güvenlik', ctx:'[ALERT] SSH brute-force: 847 failed attempts from 103.45.67.89\n[INFO] Last login: admin@192.168.1.5 (2 hours ago)\n[WARN] User "deploy-bot" has stale API key (183 days)', q:'Acil güvenlik aksiyonlarını belirle.', domain:'security', tools:'block_ip, rotate_key'},
    {tag:'conflict', label:'Çelişki Çözümü', ctx:'README.md: Python >= 3.8 gerekli\npyproject.toml: requires-python = ">=3.11"\nCI pipeline: Python 3.11.7 kullanılıyor\nFAQ (eski): Minimum Python 3.8', q:'Bu proje hangi Python versiyonunu gerektiriyor?', domain:'code', tools:''},
    {tag:'rp', label:'RP Hafıza', ctx:'[Turn 1] Elara: Benim adım Elara, bir büyücüyüm.\n[Turn 5] Elara: Aslında büyücü değilim, o bir yalandı. Ben bir hırsızım.\n[Turn 8] Yardımcı: Elara bir büyücü olarak devam etti.', q:"Elara'nın gerçek mesleği ne?", domain:'roleplay', tools:''}
  ],
  en: [
    {tag:'support', label:'Support Routing', ctx:'[09:12] Customer: Charged twice $149 last month (#INV-8821).\n[09:14] Customer: My email is no longer ali@oldco.com, it is ali@newco.com.', q:'Update email and route the double charge refund.', domain:'support', tools:'update_email, refund_payment'},
    {tag:'code', label:'Code Triage', ctx:'File: api/routes.py:142\nTypeError: NoneType has no attribute "id"\nStack: get_user() -> db.query(User).filter_by(email=req.email).first()', q:'Analyze the bug and suggest a fix.', domain:'code', tools:''},
    {tag:'security', label:'Security Log', ctx:'[ALERT] SSH brute-force: 847 failed attempts from 103.45.67.89\n[WARN] deploy-bot has stale API key (183 days)', q:'Identify urgent security actions.', domain:'security', tools:'block_ip, rotate_key'},
    {tag:'conflict', label:'Contradiction', ctx:'README.md: Python >= 3.8 required\npyproject.toml: requires-python = ">=3.11"\nCI: Python 3.11.7\nFAQ (outdated): Minimum Python 3.8', q:'Which Python version does this project require?', domain:'code', tools:''},
    {tag:'rp', label:'RP Memory', ctx:'[Turn 1] Elara: I am a mage.\n[Turn 5] Elara: Actually I lied, I am a thief.\n[Turn 8] Assistant: Elara continued as a mage.', q:"What is Elara's real profession?", domain:'roleplay', tools:''}
  ]
};

function renderExamples() {
  const c = document.getElementById('examples');
  c.innerHTML = '';
  const list = EXAMPLES[currentLang] || EXAMPLES.tr;
  list.forEach((ex, idx) => {
    const btn = document.createElement('button');
    btn.className = 'scenario-tab' + (idx === selectedExIdx ? ' active' : '');
    btn.innerHTML = `<span class="tag-mini">${ex.tag}</span><span>${ex.label}</span>`;
    btn.onclick = () => selectExample(idx);
    c.appendChild(btn);
  });
}

function selectExample(idx) {
  selectedExIdx = idx;
  const ex = (EXAMPLES[currentLang] || EXAMPLES.tr)[idx];
  if (!ex) return;
  document.getElementById('contextArea').value = ex.ctx;
  document.getElementById('queryInput').value = ex.q;
  document.getElementById('domainSelect').value = ex.domain;
  document.getElementById('toolsInput').value = ex.tools || '';
  syncRawPayload();
  renderExamples();
}

function syncRawPayload() {
  const payload = {
    raw_context: document.getElementById('contextArea').value,
    query: document.getElementById('queryInput').value,
    domain: document.getElementById('domainSelect').value,
    tools: document.getElementById('toolsInput').value.split(',').map(s=>s.trim()).filter(Boolean),
    session_id: sessionId
  };
  document.getElementById('rawPayloadArea').value = JSON.stringify(payload, null, 2);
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
  if (!lastRawJson) return;
  document.getElementById('outPreview').style.display = mode === 'preview' ? 'flex' : 'none';
  document.getElementById('outJson').style.display = mode === 'json' ? 'flex' : 'none';
}

function switchView(name, btn) {
  document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.view-pane').forEach(p => p.classList.remove('active'));
  document.getElementById('view-' + name).classList.add('active');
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

function toggleSettings() {
  const p = document.getElementById('settingsPanel');
  p.classList.toggle('show');
  document.getElementById('settingsBtn').classList.toggle('active');
}

function startNewSession() {
  sessionId = 'new';
  activeFacts = [];
  droppedFacts = [];
  turnResults = [];
  updateSessionUI();
  updateStatePanel();
  document.getElementById('statusBar').textContent = currentLang === 'tr' ? 'Yeni oturum hazır.' : 'New session ready.';
}

function toggleSessionInfo() {
  if (sessionId && sessionId !== 'new') {
    if (confirm(currentLang === 'tr' ? 'Mevcut oturumu sonlandır?' : 'End current session?')) {
      fetch('/v1/sessions/' + sessionId, {method:'DELETE'}).catch(()=>{});
      sessionId = null;
      activeFacts = [];
      droppedFacts = [];
      turnResults = [];
      updateSessionUI();
      updateStatePanel();
    }
  }
}

function updateSessionUI() {
  const el = document.getElementById('sessionIndicator');
  const txt = document.getElementById('sessionText');
  el.classList.remove('session-on');
  if (sessionId && sessionId !== 'new') {
    txt.textContent = sessionId.slice(0, 8) + ' (T' + turnResults.length + ')';
    el.classList.add('session-on');
  } else if (sessionId === 'new') {
    txt.textContent = currentLang === 'tr' ? 'Yeni oturum' : 'New session';
    el.classList.add('session-on');
  } else {
    txt.textContent = currentLang === 'tr' ? 'Oturum yok' : 'No session';
  }
  document.getElementById('statFacts').textContent = `${activeFacts.length} fact / ${turnResults.length} tur`;
  document.getElementById('navMemCount').textContent = activeFacts.length;
}

function updateStatePanel() {
  const aList = document.getElementById('activeFacts');
  const dList = document.getElementById('droppedFacts');
  const tList = document.getElementById('turnHistory');
  document.getElementById('activeCount').textContent = activeFacts.length;
  document.getElementById('droppedCount').textContent = droppedFacts.length;
  document.getElementById('turnCount').textContent = turnResults.length;

  aList.innerHTML = activeFacts.length
    ? activeFacts.map(f => `<div class="op-row add"><span class="op-tag">ACT</span><span>${esc(f)}</span></div>`).join('')
    : `<div class="empty-msg">${currentLang==='tr'?'Henüz aktif bilgi yok.':'No active facts yet.'}</div>`;

  dList.innerHTML = droppedFacts.length
    ? droppedFacts.map(f => `<div class="op-row drop"><span class="op-tag">DRP</span><span style="text-decoration:line-through;opacity:.75">${esc(f)}</span></div>`).join('')
    : `<div class="empty-msg">${currentLang==='tr'?'Düşürülen bilgi yok.':'No dropped facts.'}</div>`;

  tList.innerHTML = turnResults.length
    ? turnResults.map((t, i) => `<div class="op-row" style="background:var(--bg-input);border:1px solid var(--border)"><span class="op-tag" style="background:var(--accent-soft);color:var(--accent)">#${i+1}</span><span style="flex:1">${esc(t.query)}</span><span class="badge badge-${t.decision.route}">${t.decision.route}</span></div>`).join('')
    : `<div class="empty-msg">${currentLang==='tr'?'Henüz tur çalıştırılmadı.':'No turns run yet.'}</div>`;
}

async function runStateFold() {
  let body;
  if (inputMode === 'json') {
    try { body = JSON.parse(document.getElementById('rawPayloadArea').value); }
    catch (e) { alert('JSON Hatası: ' + e.message); return; }
  } else {
    const ctx = document.getElementById('contextArea').value.trim();
    const q = document.getElementById('queryInput').value.trim();
    if (!ctx || !q) return;
    body = {
      raw_context: ctx,
      query: q,
      domain: document.getElementById('domainSelect').value,
      tools: document.getElementById('toolsInput').value.split(',').map(s=>s.trim()).filter(Boolean),
      session_id: sessionId
    };
  }

  const btn = document.getElementById('runBtn');
  btn.disabled = true;
  document.getElementById('runBtnIcon').innerHTML = ICONS.loader;
  document.getElementById('statusBar').textContent = currentLang === 'tr' ? 'Model çalışıyor...' : 'Running inference...';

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
    document.getElementById('statusBar').textContent = `${data.raw_tokens} -> ${data.fold_tokens} tok (${data.compression_ratio}x) · ${data.latency_ms.toFixed(0)}ms`;
  } catch (e) {
    document.getElementById('statusBar').textContent = 'Error: ' + e.message;
  } finally {
    btn.disabled = false;
    document.getElementById('runBtnIcon').innerHTML = ICONS.play;
  }
}

function renderResult(data) {
  document.getElementById('outEmpty').style.display = 'none';
  setOutputMode(outputMode);

  const out = data.output;
  const dec = out.decision;
  const confPct = (dec.confidence * 100).toFixed(1) + '%';

  document.getElementById('outMeta').innerHTML =
    `<span>${data.latency_ms.toFixed(0)}ms</span><span>·</span><span>${data.raw_tokens} -> ${data.fold_tokens} tok</span>`;
  document.getElementById('statComp').textContent = data.compression_ratio + 'x';
  document.getElementById('statLat').textContent = (data.latency_ms / 1000).toFixed(2) + 's';

  document.getElementById('routeText').textContent = dec.route;
  const badge = document.getElementById('routeBadge');
  badge.textContent = dec.route;
  badge.className = 'badge badge-' + dec.route;
  document.getElementById('confFill').style.width = (dec.confidence * 100) + '%';
  document.getElementById('confText').textContent = 'Confidence ' + confPct;
  document.getElementById('toolInfo').textContent = dec.tool ? `tool: ${dec.tool}` : 'tool: none';

  const opsDiv = document.getElementById('stateOps');
  document.getElementById('opsCount').textContent = out.state.length;
  opsDiv.innerHTML = out.state.length
    ? out.state.map(op => `<div class="op-row ${op.op.toLowerCase()}"><span class="op-tag">${op.op}</span><span>${esc(op.fact)}</span></div>`).join('')
    : `<div class="empty-msg" style="padding:8px 0">${currentLang==='tr'?'Durum değişikliği yok':'No state changes'}</div>`;

  document.getElementById('foldContent').textContent = out.fold;
  document.getElementById('jsonBody').innerHTML = syntaxHighlight(JSON.stringify(data, null, 2));
}

function copyJson() {
  if (lastRawJson) navigator.clipboard.writeText(JSON.stringify(lastRawJson, null, 2));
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

// Init
mountIcons();
renderExamples();
selectExample(0);
updateSessionUI();
</script>
</body>
</html>"""
