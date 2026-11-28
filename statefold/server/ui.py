"""
StateFold — Minimalist 4-Tab AI Control Room
90-60-10 Space Gray & Soft Gray · ZERO Blue · Semantic +Green/-Red Diff · TR/EN Switch
Tabs: 1. Finance & Live HN | 2. Code Bug Finder | 3. Company Dataset | 4. AI Chatbot
"""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>StateFold</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23111214'/%3E%3Ctext x='14' y='47' font-family='Arial Black,sans-serif' font-size='40' font-weight='900' fill='%23F2F3F5'%3ES%3C/text%3E%3Crect x='44' y='37' width='10' height='10' fill='%23F2F3F5'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
/* Snow White Minimalist · ZERO BLUE · Projector Scale · Semantic +Green / -Red only for ADD/DROP */
:root{
  --bg-90:#FFFFFF;
  --surf-60:#F5F6F8;
  --surf-hi:#EAECEF;
  --line:#D9DCE2;
  --accent-10:#111214;
  --ink:#141518;
  --muted:#5A5F69;
  --dim:#858B96;

  --add:#059669;
  --add-bg:#ECFDF5;
  --add-bd:#6EE7B7;
  --drop:#DC2626;
  --drop-bg:#FEF2F2;
  --drop-bd:#FCA5A5;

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
  font-weight:700;
  -webkit-font-smoothing:antialiased;
}

.shell{
  width:100vw;
  height:100vh;
  padding:20px 30px 22px;
  display:flex;
  flex-direction:column;
  gap:16px;
}

/* ── TOP BAR WITH 4 TABS + TR/EN SWITCHER ───────────────────────── */
.topbar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:18px;
}
.logo{
  font-family:var(--display);
  font-size:38px;
  line-height:1;
  letter-spacing:-.045em;
  color:var(--accent-10);
  display:inline-flex;
  align-items:baseline;
  user-select:none;
}
.logo-dot{
  display:inline-block;
  width:10px;
  height:10px;
  background:var(--accent-10);
  margin-left:4px;
}

.nav-tabs{
  display:flex;
  align-items:center;
  gap:6px;
  background:var(--surf-60);
  border:2px solid var(--line);
  border-radius:14px;
  padding:5px;
}
.nav-tab{
  border:none;
  background:transparent;
  color:var(--muted);
  font-family:var(--mono);
  font-size:15px;
  font-weight:700;
  letter-spacing:.04em;
  text-transform:uppercase;
  padding:12px 20px;
  border-radius:10px;
  cursor:pointer;
  transition:background .12s,color .12s;
  white-space:nowrap;
}
.nav-tab:hover{color:var(--ink)}
.nav-tab.active{
  background:var(--accent-10);
  color:#FFFFFF;
}

.top-right{
  display:flex;
  align-items:center;
  gap:10px;
}
.lang-switch{
  display:inline-flex;
  background:var(--surf-60);
  border:2px solid var(--line);
  border-radius:12px;
  padding:4px;
  gap:4px;
}
.lang-btn{
  border:none;
  background:transparent;
  color:var(--muted);
  font-family:var(--mono);
  font-size:15px;
  font-weight:700;
  padding:10px 18px;
  border-radius:8px;
  cursor:pointer;
}
.lang-btn.active{
  background:var(--accent-10);
  color:#FFFFFF;
}

.btn{
  height:56px;
  padding:0 24px;
  border-radius:12px;
  border:2px solid var(--line);
  background:#FFFFFF;
  color:var(--ink);
  font-family:var(--mono);
  font-size:15px;
  font-weight:700;
  letter-spacing:.04em;
  text-transform:uppercase;
  cursor:pointer;
  white-space:nowrap;
}
.btn:hover{background:var(--surf-hi);border-color:var(--ink)}
.btn.primary{
  background:var(--accent-10);
  border-color:var(--accent-10);
  color:#FFFFFF;
}
.btn.primary:hover{opacity:.9}
.btn:disabled{opacity:.4;cursor:not-allowed}

/* ── TAB VIEWS ──────────────────────────────────────────────────── */
.view{
  display:none;
  flex:1;
  min-height:0;
  flex-direction:column;
  gap:14px;
}
.view.active{display:flex}

/* ── INPUT BAR ──────────────────────────────────────────────────── */
.input-bar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  gap:12px;
  padding:10px 14px;
  border-radius:16px;
  background:var(--surf-60);
  border:2px solid var(--line);
}
.txt-input{
  flex:1;
  min-width:0;
  height:56px;
  border:none;
  background:transparent;
  color:var(--accent-10);
  font-family:var(--sans);
  font-size:21px;
  font-weight:800;
  outline:none;
  padding:0 8px;
}
.txt-input::placeholder{color:var(--dim)}

/* ── TWO-COLUMN GRID ────────────────────────────────────────────── */
.grid-2{
  flex:1;
  min-height:0;
  display:grid;
  grid-template-columns:1.15fr 1fr;
  gap:18px;
}
.panel{
  min-height:0;
  background:#FFFFFF;
  border:2px solid var(--line);
  border-radius:16px;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}
.panel-head{
  flex-shrink:0;
  padding:14px 20px;
  background:var(--surf-60);
  border-bottom:2px solid var(--line);
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
}
.panel-title{
  font-family:var(--mono);
  font-size:15.5px;
  font-weight:700;
  letter-spacing:.06em;
  text-transform:uppercase;
  color:var(--accent-10);
}
.panel-meta{
  font-family:var(--mono);
  font-size:14px;
  font-weight:700;
  color:var(--muted);
}
.scroll{
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:16px 18px;
  display:flex;
  flex-direction:column;
  gap:12px;
}

/* ── SEMANTIC +GREEN / -RED MEMORY DIFF ROWS ────────────────────── */
.op-row{
  padding:15px 18px;
  border-radius:12px;
  display:flex;
  flex-direction:column;
  gap:6px;
  animation:fadeIn .22s ease;
}
.op-row.add{
  background:var(--add-bg);
  border:2px solid var(--add-bd);
  border-left:6px solid var(--add);
}
.op-row.drop{
  background:var(--drop-bg);
  border:2px solid var(--drop-bd);
  border-left:6px solid var(--drop);
}
@keyframes fadeIn{
  from{opacity:0;transform:translateY(-4px)}
  to{opacity:1;transform:translateY(0)}
}
.op-top{
  display:flex;
  align-items:flex-start;
  justify-content:space-between;
  gap:12px;
}
.op-text{
  font-size:19px;
  font-weight:800;
  line-height:1.38;
  text-decoration:none;
}
.op-row.add .op-text{color:var(--add)}
.op-row.drop .op-text{color:var(--drop);text-decoration:line-through}
.op-tag{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  padding:5px 11px;
  border-radius:6px;
}
.op-row.add .op-tag{background:var(--add);color:#FFFFFF}
.op-row.drop .op-tag{background:var(--drop);color:#FFFFFF}
.op-sub{
  font-family:var(--mono);
  font-size:12px;
  color:var(--muted);
}

/* ── LIVE HN STORIES ────────────────────────────────────────────── */
.story{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  padding:11px 14px;
  border-radius:10px;
  background:var(--bg-90);
  border:1px solid var(--line);
  text-decoration:none;
  color:var(--ink);
}
.story.matched{border-color:var(--add);background:var(--add-bg)}
.story-title{
  font-size:15px;
  font-weight:700;
  overflow:hidden;
  text-overflow:ellipsis;
  white-space:nowrap;
}
.story-pts{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:12px;
  color:var(--muted);
}
.story.matched .story-pts{color:var(--add)}

/* ── CODE / DATA EDITORS & OUTPUTS ──────────────────────────────── */
.editor{
  flex:1;
  width:100%;
  min-height:0;
  resize:none;
  border:none;
  background:var(--bg-90);
  color:var(--ink);
  font-family:var(--mono);
  font-size:13.5px;
  line-height:1.52;
  padding:16px;
  outline:none;
}
.result-box{
  padding:16px 18px;
  border-radius:12px;
  background:var(--surf-hi);
  border:1px solid var(--line);
  font-size:17px;
  font-weight:700;
  line-height:1.5;
  color:var(--accent-10);
  white-space:pre-wrap;
}

/* ── CHATBOT ────────────────────────────────────────────────────── */
.chat-wrap{
  flex:1;
  min-height:0;
  background:var(--surf-60);
  border:1px solid var(--line);
  border-radius:14px;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}
.chat-msgs{
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:18px 22px;
  display:flex;
  flex-direction:column;
  gap:12px;
}
.msg{
  max-width:78%;
  padding:13px 17px;
  border-radius:12px;
  font-size:16px;
  line-height:1.48;
  white-space:pre-wrap;
}
.msg.user{
  align-self:flex-end;
  background:var(--accent-10);
  color:var(--bg-90);
  font-weight:700;
}
.msg.bot{
  align-self:flex-start;
  background:var(--surf-hi);
  color:var(--ink);
  border:1px solid var(--line);
}
.msg-ms{
  display:block;
  margin-top:5px;
  font-family:var(--mono);
  font-size:11px;
  color:var(--muted);
}

.empty{
  padding:20px 6px;
  font-family:var(--mono);
  font-size:13.5px;
  color:var(--muted);
}

.preset-row{
  display:flex;
  flex-wrap:wrap;
  gap:10px;
}
.preset-btn{
  padding:10px 16px;
  border-radius:10px;
  border:2px solid var(--line);
  background:var(--surf-60);
  color:var(--ink);
  font-family:var(--sans);
  font-size:14.5px;
  font-weight:700;
  cursor:pointer;
  transition:all .14s;
  text-align:left;
}
.preset-btn:hover{
  background:var(--accent-10);
  color:#FFFFFF;
  border-color:var(--accent-10);
}

.raw-dump{
  flex:1;
  overflow:auto;
  padding:14px 16px;
  background:#FAFAFB;
  color:#3F444D;
  font-family:var(--mono);
  font-size:13px;
  line-height:1.5;
  white-space:pre;
  word-break:break-all;
}
.raw-dump::-webkit-scrollbar{width:8px;height:8px}
.raw-dump::-webkit-scrollbar-thumb{background:#C5C9D1;border-radius:99px}

.kpi-strip{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:14px;
  padding:10px 18px;
  background:var(--surf-60);
  border:2px solid var(--line);
  border-radius:14px;
}
.kpi-items{
  display:flex;
  align-items:center;
  gap:28px;
  flex-wrap:wrap;
}
.kpi-item{
  display:flex;
  align-items:baseline;
  gap:8px;
}
.kpi-lbl{
  font-family:var(--mono);
  font-size:12.5px;
  font-weight:700;
  color:var(--muted);
  text-transform:uppercase;
}
.kpi-val{
  font-family:var(--mono);
  font-size:16.5px;
  font-weight:700;
  color:var(--accent-10);
}
.kpi-val.add{color:var(--add)}
.kpi-val.drop{color:var(--drop)}
.export-btn{
  height:36px;
  padding:0 14px;
  border-radius:9px;
  border:2px solid var(--line);
  background:#FFFFFF;
  color:var(--ink);
  font-family:var(--mono);
  font-size:12.5px;
  font-weight:700;
  cursor:pointer;
  text-decoration:none;
  display:inline-flex;
  align-items:center;
}
.export-btn:hover{background:var(--accent-10);color:#FFFFFF;border-color:var(--accent-10)}
</style>
</head>
<body>
<div class="shell">

  <!-- TOP BAR: LOGO + 4 MAIN TABS + TR/EN SWITCH -->
  <header class="topbar">
    <div class="logo">StateFold<span class="logo-dot"></span></div>

    <nav class="nav-tabs" id="mainNav">
      <button class="nav-tab active" data-view="vFinance" id="tFinance">1. FİNANS &amp; DATASET</button>
      <button class="nav-tab" data-view="vCode" id="tCode">2. KOD HATA BULUCU</button>
      <button class="nav-tab" data-view="vCompany" id="tCompany">3. ŞİRKET VERİSİ</button>
      <button class="nav-tab" data-view="vChat" id="tChat">4. CHATBOT</button>
    </nav>

    <div class="top-right">
      <a class="export-btn" href="/architecture" target="_blank" rel="noopener" id="archBtn" style="height:46px;padding:0 16px;font-size:14px">AI MİMARİSİ ↗</a>
      <div class="lang-switch">
        <button class="lang-btn active" data-lang="tr">TR</button>
        <button class="lang-btn" data-lang="en">EN</button>
      </div>
    </div>
  </header>

  <!-- LIVE PERSISTENT STARTUP TELEMETRY STRIP (SQLite) -->
  <div class="kpi-strip">
    <div class="kpi-items">
      <div class="kpi-item"><span class="kpi-lbl" id="kTokLbl">TASARRUF TOKEN</span><span class="kpi-val" id="kTokens">0</span></div>
      <div class="kpi-item"><span class="kpi-lbl" id="kCompLbl">ORT. SIKIŞTIRMA</span><span class="kpi-val" id="kComp">0×</span></div>
      <div class="kpi-item"><span class="kpi-lbl" id="kUsdLbl">BULUT TASARRUFU</span><span class="kpi-val add" id="kUsd">$0.00</span></div>
      <div class="kpi-item"><span class="kpi-lbl" id="kLedLbl">SQLITE DEFTER</span><span class="kpi-val"><span class="add" id="kAdds">0+</span> / <span class="drop" id="kDrops">0−</span></span></div>
    </div>
    <a class="export-btn" href="/v1/memory/export" id="exportBtn">JSON DIŞA AKTAR</a>
  </div>

  <!-- ═══════════════════════════════════════════════════════════════ -->
  <!-- TAB 1: FINANCE & 10,000+ RAW DATASET                            -->
  <!-- ═══════════════════════════════════════════════════════════════ -->
  <section id="vFinance" class="view active">
    <div class="input-bar">
      <input id="hnRule" class="txt-input" type="text" value="" placeholder="Kuralını veya sorunu yaz (örn. yapay zeka gelişmelerini hafızaya ekle)..." />
      <button class="btn primary" id="hnRunBtn">BAŞLAT</button>
      <button class="btn" id="hnPauseBtn">DURDUR</button>
      <button class="btn" id="hnResetBtn">SIFIRLA</button>
    </div>
    <div class="preset-row" id="finPresets"></div>

    <div class="grid-2">
      <div class="panel">
        <div class="panel-head">
          <span class="panel-title" id="hnMemTitle">HAFIZA (+ EKLE / − ÇIKAR)</span>
          <span class="panel-meta" id="hnMeta">0 + · 0 −</span>
        </div>
        <div class="scroll" id="hnMemList">
          <div class="empty" id="hnEmpty">Hazır bir kural seç veya yukarıya kendi kuralını yazıp BAŞLAT'a bas.</div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <span class="panel-title" id="dsTitle">DATASET</span>
          <span class="panel-meta" id="hnFeedMeta">10,240 RAW ROWS</span>
        </div>
        <div class="raw-dump" id="hnFeedList"></div>
      </div>
    </div>
  </section>

  <!-- ═══════════════════════════════════════════════════════════════ -->
  <!-- TAB 2: CODE BUG FINDER                                          -->
  <!-- ═══════════════════════════════════════════════════════════════ -->
  <section id="vCode" class="view">
    <div class="input-bar">
      <input id="codeQuery" class="txt-input" type="text" value="" placeholder="Kodda ne aramak istediğini yaz (boş bırakırsan tüm hataları bulur)..." />
      <button class="btn primary" id="codeRunBtn">HATALARI BUL</button>
    </div>
    <div class="preset-row" id="codePresets"></div>

    <div class="grid-2">
      <div class="panel">
        <div class="panel-head">
          <span class="panel-title" id="codeSrcTitle">KAYNAK KOD (ÇOKLU HATA)</span>
          <span class="panel-meta">payment_service.py</span>
        </div>
        <textarea id="codeEditor" class="editor" spellcheck="false">import sqlite3, threading

API_SECRET = "sk_live_98a1f_hardcoded_key"  # hardcoded secret
balances = {"acc_1": 1000.0}

def get_user(conn, username):
    # SQL Injection vulnerability
    q = f"SELECT * FROM users WHERE username = '{username}'"
    return conn.execute(q).fetchone()

def charge_account(account_id, amount):
    # Race condition (no lock) + off-by-one allows negative balance
    if balances.get(account_id, 0) >= amount - 10:
        balances[account_id] = balances[account_id] - amount
        return True
    return False

def get_discount(user):
    # Unhandled NoneType crash if user has no 'tier'
    return user["tier"].upper() == "ENTERPRISE"

def process_webhook(events):
    cache = []
    for e in events:
        cache.append(e)  # unbounded memory growth if persisted globally
    return len(cache)</textarea>
      </div>

      <div class="panel">
        <div class="panel-head">
          <span class="panel-title" id="codeRepTitle">HATA RAPORU &amp; HAFIZA</span>
          <span class="panel-meta" id="codeMeta">—</span>
        </div>
        <div class="scroll" id="codeOut">
          <div class="empty" id="codeEmpty">HATALARI BUL'a bas veya yukarıya özel soru yaz.</div>
        </div>
      </div>
    </div>
  </section>

  <!-- ═══════════════════════════════════════════════════════════════ -->
  <!-- TAB 3: COMPANY DATASET                                          -->
  <!-- ═══════════════════════════════════════════════════════════════ -->
  <section id="vCompany" class="view">
    <div class="input-bar">
      <input id="compQuery" class="txt-input" type="text" value="" placeholder="Şirket verisi hakkında istediğin soruyu yaz..." />
      <button class="btn primary" id="compRunBtn">ANALİZ ET</button>
    </div>
    <div class="preset-row" id="compPresets"></div>

    <div class="grid-2">
      <div class="panel">
        <div class="panel-head">
          <span class="panel-title" id="compSrcTitle">ŞİRKET VERİ SETİ (DÜZENLENEBİLİR)</span>
          <span class="panel-meta">StateFold Corp · 2027</span>
        </div>
        <textarea id="compEditor" class="editor" spellcheck="false">[2027-01-10] COMPANY: Helios Cloud Inc. (Delaware C-Corp). Headcount: 42 employees.
[2027-02-01] FINANCIALS Q1: MRR $180,000, Monthly Burn $110,000, Cash in Bank $1,450,000.
[2027-03-15] PRICING (OLD): Pro plan $49/mo, Enterprise plan $399/mo.
[2027-04-02] CLIENT CONTRACT: NovaCart signed $48,000/yr annual contract (Account Owner: Elif Kaya).
[2027-05-12] BOARD UPDATE (SUPERSEDES MARCH): Pro plan updated to $79/mo, Enterprise updated to $599/mo.
[2027-06-01] FINANCIALS Q2: MRR grew to $265,000 (+47%), Monthly Burn reduced to $92,000, Cash in Bank $1,980,000, Runway 21.5 months.
[2027-06-18] HR UPDATE: CTO changed from Ahmet Demir to Selin Arslan. Open roles: 3 Senior ML Engineers.
[2027-07-04] CHURN ALERT: VaultPay ($18,000/yr) requested cancellation due to latency; retention offer of 20% discount approved by CEO.</textarea>
      </div>

      <div class="panel">
        <div class="panel-head">
          <span class="panel-title" id="compRepTitle">ANALİZ &amp; HAFIZA (+ / −)</span>
          <span class="panel-meta" id="compMeta">—</span>
        </div>
        <div class="scroll" id="compOut">
          <div class="empty" id="compEmpty">Yukarıya şirket verisiyle ilgili bir soru yazıp ANALİZ ET'e bas.</div>
        </div>
      </div>
    </div>
  </section>

  <!-- ═══════════════════════════════════════════════════════════════ -->
  <!-- TAB 4: AI CHATBOT                                               -->
  <!-- ═══════════════════════════════════════════════════════════════ -->
  <section id="vChat" class="view">
    <div class="chat-wrap">
      <div class="panel-head">
        <span class="panel-title" id="chatTitle">STATEFOLD AI CHATBOT</span>
        <button class="btn" id="chatClearBtn" style="height:32px;padding:0 12px;font-size:11.5px">TEMİZLE</button>
      </div>
      <div class="chat-msgs" id="chatMsgs">
        <div class="empty" id="chatEmpty">Herhangi bir soru yaz — Türkçe veya İngilizce anında yanıtlar.</div>
      </div>
    </div>

    <div class="preset-row" id="chatPresets"></div>
    <div class="input-bar">
      <input id="chatInput" class="txt-input" type="text" value="" placeholder="Mesajını yaz..." />
      <button class="btn primary" id="chatSendBtn">GÖNDER</button>
    </div>
  </section>

</div>

<script>
// ── I18N (TR / EN) ─────────────────────────────────────────────────
const I18N = {
  tr: {
    tFinance: '1. FİNANS & DATASET',
    tCode: '2. KOD HATA BULUCU',
    tCompany: '3. ŞİRKET VERİSİ',
    tChat: '4. CHATBOT',
    hnPh: 'Kuralını veya sorunu yaz (örn. yapay zeka gelişmelerini hafızaya ekle)...',
    hnRun: 'BAŞLAT',
    hnPause: 'DURDUR',
    hnResume: 'DEVAM',
    hnReset: 'SIFIRLA',
    hnMemTitle: 'HAFIZA (+ EKLE / − ÇIKAR)',
    dsTitle: 'DATASET',
    hnEmpty: "Hazır bir kural seç veya yukarıya kendi kuralını yazıp BAŞLAT'a bas.",
    codePh: 'Kodda ne aramak istediğini yaz (boş bırakırsan tüm hataları bulur)...',
    codeRun: 'HATALARI BUL',
    codeSrcTitle: 'KAYNAK KOD (ÇOKLU HATA)',
    codeRepTitle: 'HATA RAPORU & HAFIZA (+ / −)',
    codeEmpty: "Hazır bir seçenek tıkla, HATALARI BUL'a bas veya özel soru yaz.",
    compPh: 'Şirket verisi hakkında istediğin soruyu yaz...',
    compRun: 'ANALİZ ET',
    compSrcTitle: 'ŞİRKET VERİ SETİ (DÜZENLENEBİLİR)',
    compRepTitle: 'ANALİZ & HAFIZA (+ / −)',
    compEmpty: "Hazır bir soru seç veya yukarıya yazıp ANALİZ ET'e bas.",
    chatTitle: 'STATEFOLD AI CHATBOT',
    chatClear: 'TEMİZLE',
    chatPh: 'Mesajını yaz...',
    chatSend: 'GÖNDER',
    chatEmpty: 'Hazır soru seç veya kendi mesajını yaz — Türkçe/İngilizce anında yanıtlar.',
    defaultCodeQ: 'Bu koddaki tüm güvenlik, mantık ve bellek hatalarını satır satır bul, önem derecesini ve kesin çözümünü raporla.',
    finPresets: [
      'Yapay zeka sektöründeki güncel gelişmeleri hafızaya ekle, eskileri çıkar',
      'Finans ve fiyat değişikliklerini bul, eski rakamları sil',
      'Güvenlik ihlallerini ve iptal edilen erişimleri raporla',
      'Son şirket satın alma ve yatırım turlarını özetle'
    ],
    codePresets: [
      'Tüm güvenlik açıklarını (SQLi, hardcoded secret) bul ve raporla',
      'Race condition ve bakiye mantık hatalarını bul',
      'Null/NoneType çökme ve bellek sızıntılarını listele'
    ],
    compPresets: [
      'Güncel Pro ve Enterprise fiyatları nedir? Eski fiyatları çıkar.',
      'Güncel MRR, aylık burn, nakit ve runway kaç ay?',
      'Güncel CTO kim ve VaultPay için hangi karar alındı?'
    ],
    chatPresets: [
      'StateFold büyük verileri nasıl 1000x sıkıştırıyor?',
      'ADD ve DROP hafıza mekanizması ne işe yarar?',
      'Bir AI şirketi insan hands olmadan ne kadar otonom olabilir?'
    ]
  },
  en: {
    tFinance: '1. FINANCE & DATASET',
    tCode: '2. CODE BUG FINDER',
    tCompany: '3. COMPANY DATASET',
    tChat: '4. CHATBOT',
    hnPh: 'Write your rule or query (e.g. add latest AI developments to memory)...',
    hnRun: 'START',
    hnPause: 'PAUSE',
    hnResume: 'RESUME',
    hnReset: 'RESET',
    hnMemTitle: 'MEMORY (+ ADD / − DROP)',
    dsTitle: 'DATASET',
    hnEmpty: 'Pick a ready prompt below or write your own rule and press START.',
    codePh: 'Ask about this code (leave empty to auto-find all bugs)...',
    codeRun: 'FIND BUGS',
    codeSrcTitle: 'SOURCE CODE (MULTI-BUG)',
    codeRepTitle: 'BUG REPORT & MEMORY (+ / −)',
    codeEmpty: 'Pick a preset, press FIND BUGS, or write a custom question.',
    compPh: 'Ask any question about the company dataset...',
    compRun: 'ANALYZE',
    compSrcTitle: 'COMPANY DATASET (EDITABLE)',
    compRepTitle: 'ANALYSIS & MEMORY (+ / −)',
    compEmpty: 'Pick a preset or write a question above and press ANALYZE.',
    chatTitle: 'STATEFOLD AI CHATBOT',
    chatClear: 'CLEAR',
    chatPh: 'Type your message...',
    chatSend: 'SEND',
    chatEmpty: 'Pick a preset or type anything — responds in English or Turkish.',
    defaultCodeQ: 'Find all security, logic, and memory bugs in this code, report severity and exact fix for each.',
    finPresets: [
      'Add latest AI sector developments to memory, drop outdated ones',
      'Find finance & pricing updates, remove superseded figures',
      'Report security breaches and revoked credentials',
      'Summarize latest M&A deals and funding rounds'
    ],
    codePresets: [
      'Find all security vulnerabilities (SQLi, hardcoded secret) and report fixes',
      'Find race conditions and negative balance logic bugs',
      'List NoneType crash risks and memory leaks'
    ],
    compPresets: [
      'What are the current Pro and Enterprise prices? Drop old ones.',
      'What are current MRR, monthly burn, cash, and runway?',
      'Who is the current CTO and what happened with VaultPay?'
    ],
    chatPresets: [
      'How does StateFold compress huge raw datasets by 1000x?',
      'How does the ADD and DROP memory ledger work?',
      'How can an autonomous AI LLC operate with minimal human hands?'
    ]
  }
};

let lang = 'tr';
function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

function renderPresets() {
  const t = I18N[lang];
  const bind = (id, list, inputId, runFn) => {
    const el = document.getElementById(id);
    if (!el) return;
    el.innerHTML = list.map((txt, idx) =>
      `<button type="button" class="preset-btn" data-idx="${idx}">${esc(txt)}</button>`
    ).join('');
    el.querySelectorAll('.preset-btn').forEach(b => {
      b.addEventListener('click', () => {
        document.getElementById(inputId).value = list[Number(b.dataset.idx)];
        runFn();
      });
    });
  };
  bind('finPresets', t.finPresets, 'hnRule', () => document.getElementById('hnRunBtn').click());
  bind('codePresets', t.codePresets, 'codeQuery', () => runCodeAudit());
  bind('compPresets', t.compPresets, 'compQuery', () => runCompanyAnalysis());
  bind('chatPresets', t.chatPresets, 'chatInput', () => sendChat());
}

function setLang(l) {
  lang = l;
  const t = I18N[lang];
  document.querySelectorAll('.lang-btn').forEach(b => b.classList.toggle('active', b.dataset.lang === lang));
  document.getElementById('tFinance').textContent = t.tFinance;
  document.getElementById('tCode').textContent = t.tCode;
  document.getElementById('tCompany').textContent = t.tCompany;
  document.getElementById('tChat').textContent = t.tChat;
  document.getElementById('hnRule').placeholder = t.hnPh;
  document.getElementById('hnRunBtn').textContent = t.hnRun;
  document.getElementById('hnPauseBtn').textContent = hnRunning ? t.hnPause : t.hnResume;
  document.getElementById('hnResetBtn').textContent = t.hnReset;
  document.getElementById('hnMemTitle').textContent = t.hnMemTitle;
  document.getElementById('dsTitle').textContent = t.dsTitle;
  const he = document.getElementById('hnEmpty'); if (he) he.textContent = t.hnEmpty;
  document.getElementById('codeQuery').placeholder = t.codePh;
  document.getElementById('codeRunBtn').textContent = t.codeRun;
  document.getElementById('codeSrcTitle').textContent = t.codeSrcTitle;
  document.getElementById('codeRepTitle').textContent = t.codeRepTitle;
  const ce = document.getElementById('codeEmpty'); if (ce) ce.textContent = t.codeEmpty;
  document.getElementById('compQuery').placeholder = t.compPh;
  document.getElementById('compRunBtn').textContent = t.compRun;
  document.getElementById('compSrcTitle').textContent = t.compSrcTitle;
  document.getElementById('compRepTitle').textContent = t.compRepTitle;
  const coe = document.getElementById('compEmpty'); if (coe) coe.textContent = t.compEmpty;
  document.getElementById('chatTitle').textContent = t.chatTitle;
  document.getElementById('chatClearBtn').textContent = t.chatClear;
  document.getElementById('chatInput').placeholder = t.chatPh;
  document.getElementById('chatSendBtn').textContent = t.chatSend;
  const che = document.getElementById('chatEmpty'); if (che) che.textContent = t.chatEmpty;
  document.getElementById('kTokLbl').textContent = lang === 'tr' ? 'TASARRUF TOKEN' : 'TOKENS SAVED';
  document.getElementById('kCompLbl').textContent = lang === 'tr' ? 'ORT. SIKIŞTIRMA' : 'AVG COMPRESSION';
  document.getElementById('kUsdLbl').textContent = lang === 'tr' ? 'BULUT TASARRUFU' : 'CLOUD $ SAVED';
  document.getElementById('kLedLbl').textContent = lang === 'tr' ? 'SQLITE DEFTER' : 'SQLITE LEDGER';
  document.getElementById('exportBtn').textContent = lang === 'tr' ? 'JSON DIŞA AKTAR' : 'EXPORT JSON';
  document.getElementById('archBtn').textContent = lang === 'tr' ? 'AI MİMARİSİ ↗' : 'HOW AI WORKS ↗';
  renderPresets();
}

document.querySelectorAll('.lang-btn').forEach(btn => {
  btn.addEventListener('click', () => setLang(btn.dataset.lang));
});

// ── MAIN 4-TAB SWITCHING ───────────────────────────────────────────
document.querySelectorAll('#mainNav .nav-tab').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('#mainNav .nav-tab').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(btn.dataset.view).classList.add('active');
  });
});

// ── TAB 1: 10,240+ RAW MESSY DATASET ENGINE ────────────────────────
const RAW_SIGNALS = {
  412:  '[2027-01-12T08:14:02Z] AI_SECTOR_OLD | Vertex-3B latency=420ms, cost=$1.20/1M tok (DEPRECATED)',
  1289: '[2027-02-04T11:22:19Z] FINANCE_OLD | CloudGPU Enterprise pricing=$4,800/mo, Q1 gross margin=61%',
  2450: '[2027-02-19T14:05:44Z] SECURITY_OLD | Contractor Marcus Vance granted prod-db read/write access (key_id=mv_881)',
  3910: '[2027-03-08T09:40:11Z] MA_OLD | Rumor: CoreCompute raising $18M Series A at $90M cap',
  5420: '[2027-04-15T16:30:00Z] AI_SECTOR_NEW (SUPERSEDES JAN) | StateFold + Gemma-4B local inference hit 44.5 tok/s, cost=$0.04/1M tok, 1000x context compression',
  6890: '[2027-05-01T10:12:33Z] FINANCE_NEW (SUPERSEDES FEB) | CloudGPU Enterprise updated to $6,200/mo (+29%), Q2 gross margin jumped to 74%, Treasury ARR=$3.18M',
  8112: '[2027-05-20T21:18:55Z] SECURITY_NEW (CRITICAL) | Marcus Vance leaked customer logs; access key mv_881 REVOKED immediately and contractor FIRED',
  9640: '[2027-06-03T13:50:27Z] MA_NEW (CONFIRMED) | CoreCompute CLOSED $42M Series B led by Sequoia at $260M valuation; acquired VectorMesh AI for $19M'
};

const LIVE_UPDATES = [
  '[2027-06-11T09:00:01Z] AI_SECTOR_LIVE (SUPERSEDES APR) | Open-weight reasoning models cut inference VRAM by 68% with Q4_0 KV cache; edge deployment surged +210%',
  '[2027-06-12T12:15:44Z] FINANCE_LIVE (SUPERSEDES MAY) | Treasury ARR crossed $3.95M; Enterprise tier revised to $6,900/mo; Q2 burn cut from $110K to $84K',
  '[2027-06-14T18:40:19Z] SECURITY_LIVE | Zero-trust hardware keys enforced for all prod nodes; legacy SSH bastion decommissioned',
  '[2027-06-18T11:05:12Z] AI_SECTOR_LIVE (SUPERSEDES JUN-11) | Local 4B quantization achieved 62 tok/s on laptop GPUs; batch API cost dropped to $0.02/1M tok',
  '[2027-06-21T15:30:00Z] FINANCE_LIVE (SUPERSEDES JUN-12) | Q3 forward ARR reached $4.60M; gross margin hit 79%; Delaware treasury reserve topped $2.4M',
  '[2027-06-25T20:10:48Z] MA_LIVE (SUPERSEDES JUN-03) | CoreCompute announced $65M Series B extension; integrated VectorMesh AI into core inference router'
];

const UGLY_PATTERNS = [
  i => `{"ts":1799${100000+i},"svc":"ingestor-0${i%9}","lvl":"WARN","msg":"dup_pkt_drop","hex":"0x${(i*2654435761>>>0).toString(16)}","retry":${i%5},"raw":"\\u0000??ERR_${i%97}"}`,
  i => `RAW_CSV|${i}|2027-05-${String((i%28)+1).padStart(2,'0')}T${String(i%24).padStart(2,'0')}:${String(i%60).padStart(2,'0')}:00Z|NULL|NaN|;;corrupt_field_${i%41};;|price_tick=${(100+(i%99)/10).toFixed(2)}|DUPLICATE_ROW`,
  i => `>>> [SYSLOG/NOISE #${i}] pid=${1000+(i%8999)} cpu=${(i%95)}.${i%9}% mem=${400+(i%600)}MB payload=b64::e30K//BAD_CRC_${i%512}== [TRUNCATED]`,
  i => `10.${i%255}.${(i*7)%255}.${(i*13)%255} - - "GET /api/v0/health?nonce=${i}&junk=true HTTP/1.1" 304 0 "-" "bot-crawler/${i%12}.0" #ignore_noise`,
  i => `ERR_PARSE_LINE_${i} ::: {"broken_json": [1,2,NULL, "unclosed_str_${i}, "junk_arr":[0,0,0,0]  ### GARBAGE_STREAM`
];

let rawDatasetLines = [];
let rawDatasetFull = '';
let dsCycle = 0;
let dsActiveFacts = [];
let dsDroppedFacts = [];

function initRawDataset() {
  rawDatasetLines = [];
  for (let i = 1; i <= 10240; i++) {
    if (RAW_SIGNALS[i]) rawDatasetLines.push(RAW_SIGNALS[i]);
    else rawDatasetLines.push(UGLY_PATTERNS[i % UGLY_PATTERNS.length](i));
  }
  rawDatasetFull = rawDatasetLines.join('\n');
  renderRawDatasetView();
}

function renderRawDatasetView() {
  const totalRows = rawDatasetLines.length;
  const mb = (rawDatasetFull.length / 1000000).toFixed(2);
  document.getElementById('hnFeedMeta').textContent = `${totalRows.toLocaleString()} RAW ROWS · ${mb}M CHARS`;
  // Show 1,000+ visible scrollable ugly raw lines right in the DATASET panel
  const visible = rawDatasetLines.slice(0, 800).concat(
    [
      '',
      `=== ... [ ${(totalRows - 1020).toLocaleString()} MORE RAW ROWS STREAMED IN MEMORY ] ... ===`,
      '',
      ...rawDatasetLines.slice(5415, 5428),
      ...rawDatasetLines.slice(8108, 8118),
      ...rawDatasetLines.slice(-200)
    ]
  );
  document.getElementById('hnFeedList').textContent = visible.join('\n');
}

let hnRunning = false;
let hnBusy = false;
let hnTimer = null;

function scheduleHn() {
  if (hnTimer) clearTimeout(hnTimer);
  if (!hnRunning) return;
  hnTimer = setTimeout(() => { if (hnRunning && !hnBusy) runHnTick(); }, 2500);
}

async function safeJson(res) {
  const txt = await res.text();
  try { return JSON.parse(txt); }
  catch { throw new Error(txt.slice(0, 180) || `HTTP ${res.status}`); }
}

async function runHnTick() {
  if (hnBusy) return;
  const rule = document.getElementById('hnRule').value.trim();
  if (!rule) return;
  hnBusy = true;
  document.getElementById('hnMeta').textContent = `● LOOP #${dsCycle + 1} · ${dsActiveFacts.length} + · ${dsDroppedFacts.length} −`;
  try {
    dsCycle += 1;
    // Every cycle appends fresh noisy rows + rotating live update signal so continuous loop keeps finding ADD/DROP
    if (dsCycle > 1) {
      const upd = LIVE_UPDATES[(dsCycle - 2) % LIVE_UPDATES.length];
      const base = rawDatasetLines.length;
      for (let k = 1; k <= 25; k++) {
        rawDatasetLines.push(UGLY_PATTERNS[(base + k) % UGLY_PATTERNS.length](base + k));
      }
      rawDatasetLines.push(`[CYCLE #${dsCycle}] ${upd}`);
      rawDatasetFull = rawDatasetLines.join('\n');
      renderRawDatasetView();
    }

    const res = await fetch('/v1/dataset/tick', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        rule,
        raw_dataset: rawDatasetFull,
        lang,
        cycle: dsCycle,
        current_state: dsActiveFacts
      })
    });
    const d = await safeJson(res);
    if (!res.ok) throw new Error(d.detail || `HTTP ${res.status}`);

    const ops = d.output.state || [];
    for (const o of ops) {
      const f = String(o.fact || o.text || '').trim();
      if (!f) continue;
      if (o.op === 'DROP') {
        if (!dsDroppedFacts.includes(f)) dsDroppedFacts.unshift(f);
        dsActiveFacts = dsActiveFacts.filter(x => x.toLowerCase() !== f.toLowerCase());
      } else {
        if (!dsActiveFacts.includes(f)) dsActiveFacts.unshift(f);
      }
    }

    const stateTag = hnRunning ? `● LOOP #${dsCycle}` : `PAUSED #${dsCycle}`;
    document.getElementById('hnMeta').textContent =
      `${stateTag} · ${dsActiveFacts.length} + · ${dsDroppedFacts.length} − · ${d.compression_ratio}× · ${Math.round(d.latency_ms)}ms`;

    let html = `<div class="answer-box">${esc(d.output.fold)}</div>`;
    html += dsActiveFacts.slice(0, 14).map(f => `
      <div class="op-row add">
        <div class="op-top">
          <span class="op-text">+ ${esc(f)}</span>
          <span class="op-tag">+ ADD</span>
        </div>
      </div>
    `).join('');
    html += dsDroppedFacts.slice(0, 10).map(f => `
      <div class="op-row drop">
        <div class="op-top">
          <span class="op-text">− ${esc(f)}</span>
          <span class="op-tag">− DROP</span>
        </div>
      </div>
    `).join('');
    document.getElementById('hnMemList').innerHTML = html;
  } catch (e) {
    document.getElementById('hnMemList').innerHTML = `<div class="op-row drop"><span class="op-text">− ${esc(e.message)}</span></div>`;
  } finally {
    hnBusy = false;
    if (hnRunning) scheduleHn();
  }
}

document.getElementById('hnRunBtn').addEventListener('click', () => {
  if (!document.getElementById('hnRule').value.trim()) {
    document.getElementById('hnRule').focus();
    return;
  }
  hnRunning = true;
  document.getElementById('hnPauseBtn').textContent = I18N[lang].hnPause;
  if (hnTimer) clearTimeout(hnTimer);
  runHnTick();
});
document.getElementById('hnRule').addEventListener('keydown', e => {
  if (e.key === 'Enter') document.getElementById('hnRunBtn').click();
});
document.getElementById('hnPauseBtn').addEventListener('click', () => {
  hnRunning = !hnRunning;
  document.getElementById('hnPauseBtn').textContent = hnRunning ? I18N[lang].hnPause : I18N[lang].hnResume;
  if (hnRunning) scheduleHn();
  else if (hnTimer) clearTimeout(hnTimer);
});
document.getElementById('hnResetBtn').addEventListener('click', () => {
  hnRunning = false;
  if (hnTimer) clearTimeout(hnTimer);
  dsCycle = 0;
  dsActiveFacts = [];
  dsDroppedFacts = [];
  initRawDataset();
  document.getElementById('hnMeta').textContent = '0 + · 0 −';
  document.getElementById('hnMemList').innerHTML = `<div class="empty">${esc(I18N[lang].hnEmpty)}</div>`;
});

initRawDataset();
renderPresets();

async function refreshMetrics() {
  try {
    const r = await fetch('/v1/metrics');
    if (!r.ok) return;
    const m = await r.json();
    document.getElementById('kTokens').textContent = (m.tokens_saved || 0).toLocaleString();
    document.getElementById('kComp').textContent = `${m.avg_compression_ratio || 0}×`;
    document.getElementById('kUsd').textContent = `$${Number(m.est_usd_saved || 0).toFixed(2)}`;
    document.getElementById('kAdds').textContent = `${m.total_adds || 0}+`;
    document.getElementById('kDrops').textContent = `${m.total_drops || 0}−`;
  } catch {}
}
refreshMetrics();
setInterval(refreshMetrics, 4000);

// ── SHARED STATEFOLD RUNNER (TABS 2 & 3) ───────────────────────────
function renderOps(ops) {
  return (ops || []).map(o => {
    const isDrop = o.op === 'DROP';
    const txt = String(o.fact || o.text || '').trim();
    if (!txt) return '';
    return `
      <div class="op-row ${isDrop ? 'drop' : 'add'}">
        <div class="op-top">
          <span class="op-text">${isDrop ? '−' : '+'} ${esc(txt)}</span>
          <span class="op-tag">${isDrop ? '− DROP' : '+ ADD'}</span>
        </div>
      </div>
    `;
  }).join('');
}

async function runCodeAudit() {
  const btn = document.getElementById('codeRunBtn');
  const code = document.getElementById('codeEditor').value.trim();
  const q = document.getElementById('codeQuery').value.trim() || I18N[lang].defaultCodeQ;
  if (!code) return;
  btn.disabled = true;
  document.getElementById('codeOut').innerHTML = '<div class="empty">...</div>';
  try {
    const res = await fetch('/v1/statefold', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ raw_context: code, query: q, domain: 'code_audit', tools: ['report_bug', 'patch_code'], session_id: 'new' })
    });
    const d = await res.json();
    if (!res.ok) throw new Error(d.detail || `HTTP ${res.status}`);
    document.getElementById('codeMeta').textContent = `${Math.round(d.latency_ms)}ms · ${d.compression_ratio}×`;
    document.getElementById('codeOut').innerHTML =
      `<div class="result-box">${esc(d.output.fold)}</div>` + renderOps(d.output.state);
  } catch (e) {
    document.getElementById('codeOut').innerHTML = `<div class="op-row drop"><span class="op-text">${esc(e.message)}</span></div>`;
  } finally {
    btn.disabled = false;
  }
}
document.getElementById('codeRunBtn').addEventListener('click', runCodeAudit);
document.getElementById('codeQuery').addEventListener('keydown', e => { if (e.key === 'Enter') runCodeAudit(); });

async function runCompanyAnalysis() {
  const btn = document.getElementById('compRunBtn');
  const dataTxt = document.getElementById('compEditor').value.trim();
  const q = document.getElementById('compQuery').value.trim();
  if (!dataTxt || !q) { document.getElementById('compQuery').focus(); return; }
  btn.disabled = true;
  document.getElementById('compOut').innerHTML = '<div class="empty">...</div>';
  try {
    const res = await fetch('/v1/statefold', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ raw_context: dataTxt, query: q, domain: 'company', tools: ['update_budget', 'retain_client'], session_id: 'new' })
    });
    const d = await res.json();
    if (!res.ok) throw new Error(d.detail || `HTTP ${res.status}`);
    document.getElementById('compMeta').textContent = `${Math.round(d.latency_ms)}ms · ${d.compression_ratio}×`;
    document.getElementById('compOut').innerHTML =
      `<div class="result-box">${esc(d.output.fold)}</div>` + renderOps(d.output.state);
  } catch (e) {
    document.getElementById('compOut').innerHTML = `<div class="op-row drop"><span class="op-text">${esc(e.message)}</span></div>`;
  } finally {
    btn.disabled = false;
  }
}
document.getElementById('compRunBtn').addEventListener('click', runCompanyAnalysis);
document.getElementById('compQuery').addEventListener('keydown', e => { if (e.key === 'Enter') runCompanyAnalysis(); });

// ── TAB 4: AI CHATBOT ──────────────────────────────────────────────
let chatHistory = [];
function renderChat() {
  const box = document.getElementById('chatMsgs');
  if (!chatHistory.length) {
    box.innerHTML = `<div class="empty" id="chatEmpty">${esc(I18N[lang].chatEmpty)}</div>`;
    return;
  }
  box.innerHTML = chatHistory.map(m => `
    <div class="msg ${m.role === 'user' ? 'user' : 'bot'}">
      ${esc(m.content)}
      ${m.ms ? `<span class="msg-ms">${Math.round(m.ms)} ms</span>` : ''}
    </div>
  `).join('');
  box.scrollTop = box.scrollHeight;
}

async function sendChat() {
  const inp = document.getElementById('chatInput');
  const btn = document.getElementById('chatSendBtn');
  const text = inp.value.trim();
  if (!text) return;
  inp.value = '';
  chatHistory.push({ role: 'user', content: text });
  renderChat();
  btn.disabled = true;
  try {
    const res = await fetch('/v1/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: text, history: chatHistory.slice(0, -1), lang })
    });
    const d = await res.json();
    if (!res.ok) throw new Error(d.detail || `HTTP ${res.status}`);
    chatHistory.push({ role: 'assistant', content: d.reply, ms: d.latency_ms });
    renderChat();
  } catch (e) {
    chatHistory.push({ role: 'assistant', content: `Error: ${e.message}` });
    renderChat();
  } finally {
    btn.disabled = false;
    inp.focus();
  }
}
document.getElementById('chatSendBtn').addEventListener('click', sendChat);
document.getElementById('chatInput').addEventListener('keydown', e => { if (e.key === 'Enter') sendChat(); });
document.getElementById('chatClearBtn').addEventListener('click', () => { chatHistory = []; renderChat(); });

setLang('tr');
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
