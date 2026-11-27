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
/* 90-60-10 Neutral Space Gray + Soft Gray (ZERO BLUE) + Semantic +Green / -Red only for ADD/DROP */
:root{
  --bg-90:#111214;
  --surf-60:#1A1B1E;
  --surf-hi:#232529;
  --line:#2E3035;
  --accent-10:#F2F3F5;
  --ink:#ECEEEF;
  --muted:#8E9196;
  --dim:#5B5E64;

  --add:#34D399;
  --add-bg:rgba(52,211,153,.11);
  --add-bd:rgba(52,211,153,.38);
  --drop:#F87171;
  --drop-bg:rgba(248,113,113,.11);
  --drop-bd:rgba(248,113,113,.38);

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
  padding:18px 28px 20px;
  display:flex;
  flex-direction:column;
  gap:14px;
}

/* ── TOP BAR WITH 4 TABS + TR/EN SWITCHER ───────────────────────── */
.topbar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:16px;
}
.logo{
  font-family:var(--display);
  font-size:32px;
  line-height:1;
  letter-spacing:-.045em;
  color:var(--accent-10);
  display:inline-flex;
  align-items:baseline;
  user-select:none;
}
.logo-dot{
  display:inline-block;
  width:8px;
  height:8px;
  background:var(--accent-10);
  margin-left:3px;
}

.nav-tabs{
  display:flex;
  align-items:center;
  gap:6px;
  background:var(--surf-60);
  border:1px solid var(--line);
  border-radius:12px;
  padding:4px;
}
.nav-tab{
  border:none;
  background:transparent;
  color:var(--muted);
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  letter-spacing:.04em;
  text-transform:uppercase;
  padding:9px 16px;
  border-radius:8px;
  cursor:pointer;
  transition:background .12s,color .12s;
  white-space:nowrap;
}
.nav-tab:hover{color:var(--ink)}
.nav-tab.active{
  background:var(--accent-10);
  color:var(--bg-90);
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
  padding:7px 14px;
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
  letter-spacing:.04em;
  text-transform:uppercase;
  cursor:pointer;
  white-space:nowrap;
}
.btn:hover{background:var(--surf-hi);border-color:var(--muted)}
.btn.primary{
  background:var(--accent-10);
  border-color:var(--accent-10);
  color:var(--bg-90);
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
  gap:10px;
  padding:8px 12px;
  border-radius:14px;
  background:var(--surf-60);
  border:1px solid var(--line);
}
.txt-input{
  flex:1;
  min-width:0;
  height:44px;
  border:none;
  background:transparent;
  color:var(--accent-10);
  font-family:var(--sans);
  font-size:18px;
  font-weight:700;
  outline:none;
  padding:0 6px;
}
.txt-input::placeholder{color:var(--dim)}

/* ── TWO-COLUMN GRID ────────────────────────────────────────────── */
.grid-2{
  flex:1;
  min-height:0;
  display:grid;
  grid-template-columns:1.25fr 1fr;
  gap:14px;
}
.panel{
  min-height:0;
  background:var(--surf-60);
  border:1px solid var(--line);
  border-radius:14px;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}
.panel-head{
  flex-shrink:0;
  padding:12px 18px;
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
  letter-spacing:.07em;
  text-transform:uppercase;
  color:var(--accent-10);
}
.panel-meta{
  font-family:var(--mono);
  font-size:12px;
  color:var(--muted);
}
.scroll{
  flex:1;
  min-height:0;
  overflow-y:auto;
  padding:14px 16px;
  display:flex;
  flex-direction:column;
  gap:9px;
}

/* ── SEMANTIC +GREEN / -RED MEMORY DIFF ROWS ────────────────────── */
.op-row{
  padding:12px 15px;
  border-radius:10px;
  display:flex;
  flex-direction:column;
  gap:4px;
  animation:fadeIn .22s ease;
}
.op-row.add{
  background:var(--add-bg);
  border:1px solid var(--add-bd);
  border-left:4px solid var(--add);
}
.op-row.drop{
  background:var(--drop-bg);
  border:1px solid var(--drop-bd);
  border-left:4px solid var(--drop);
}
@keyframes fadeIn{
  from{opacity:0;transform:translateY(-4px)}
  to{opacity:1;transform:translateY(0)}
}
.op-top{
  display:flex;
  align-items:flex-start;
  justify-content:space-between;
  gap:10px;
}
.op-text{
  font-size:16px;
  font-weight:700;
  line-height:1.35;
  text-decoration:none;
}
.op-row.add .op-text{color:var(--add)}
.op-row.drop .op-text{color:var(--drop);text-decoration:line-through}
.op-tag{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:11px;
  font-weight:700;
  padding:3px 8px;
  border-radius:5px;
}
.op-row.add .op-tag{background:var(--add);color:#09130D}
.op-row.drop .op-tag{background:var(--drop);color:#1A0909}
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
</style>
</head>
<body>
<div class="shell">

  <!-- TOP BAR: LOGO + 4 MAIN TABS + TR/EN SWITCH -->
  <header class="topbar">
    <div class="logo">StateFold<span class="logo-dot"></span></div>

    <nav class="nav-tabs" id="mainNav">
      <button class="nav-tab active" data-view="vFinance" id="tFinance">1. FİNANS &amp; CANLI HN</button>
      <button class="nav-tab" data-view="vCode" id="tCode">2. KOD HATA BULUCU</button>
      <button class="nav-tab" data-view="vCompany" id="tCompany">3. ŞİRKET VERİSİ</button>
      <button class="nav-tab" data-view="vChat" id="tChat">4. CHATBOT</button>
    </nav>

    <div class="top-right">
      <div class="lang-switch">
        <button class="lang-btn active" data-lang="tr">TR</button>
        <button class="lang-btn" data-lang="en">EN</button>
      </div>
    </div>
  </header>

  <!-- ═══════════════════════════════════════════════════════════════ -->
  <!-- TAB 1: FINANCE & LIVE HACKER NEWS AUTOMATION                    -->
  <!-- ═══════════════════════════════════════════════════════════════ -->
  <section id="vFinance" class="view active">
    <div class="input-bar">
      <input id="hnRule" class="txt-input" type="text" value="" placeholder="Kuralını veya sorunu yaz (örn. yapay zeka ile ilgili olanları hafızama ekle)..." />
      <button class="btn primary" id="hnRunBtn">BAŞLAT</button>
      <button class="btn" id="hnPauseBtn">DURDUR</button>
      <button class="btn" id="hnResetBtn">SIFIRLA</button>
    </div>

    <div class="grid-2">
      <div class="panel">
        <div class="panel-head">
          <span class="panel-title" id="hnMemTitle">HAFIZA (+ EKLE / − ÇIKAR)</span>
          <span class="panel-meta" id="hnMeta">0 + · 0 −</span>
        </div>
        <div class="scroll" id="hnMemList">
          <div class="empty" id="hnEmpty">Yukarıya kuralını yazıp BAŞLAT'a bas.</div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <span class="panel-title">CANLI AKIŞ · news.ycombinator.com</span>
          <span class="panel-meta" id="hnFeedMeta">—</span>
        </div>
        <div class="scroll" id="hnFeedList"></div>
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
    tFinance: '1. FİNANS & CANLI HN',
    tCode: '2. KOD HATA BULUCU',
    tCompany: '3. ŞİRKET VERİSİ',
    tChat: '4. CHATBOT',
    hnPh: 'Kuralını veya sorunu yaz (örn. yapay zeka ile ilgili olanları hafızama ekle)...',
    hnRun: 'BAŞLAT',
    hnPause: 'DURDUR',
    hnResume: 'DEVAM',
    hnReset: 'SIFIRLA',
    hnMemTitle: 'HAFIZA (+ EKLE / − ÇIKAR)',
    hnEmpty: "Yukarıya kuralını yazıp BAŞLAT'a bas.",
    codePh: 'Kodda ne aramak istediğini yaz (boş bırakırsan tüm hataları bulur)...',
    codeRun: 'HATALARI BUL',
    codeSrcTitle: 'KAYNAK KOD (ÇOKLU HATA)',
    codeRepTitle: 'HATA RAPORU & HAFIZA (+ / −)',
    codeEmpty: "HATALARI BUL'a bas veya yukarıya özel soru yaz.",
    compPh: 'Şirket verisi hakkında istediğin soruyu yaz...',
    compRun: 'ANALİZ ET',
    compSrcTitle: 'ŞİRKET VERİ SETİ (DÜZENLENEBİLİR)',
    compRepTitle: 'ANALİZ & HAFIZA (+ / −)',
    compEmpty: "Yukarıya şirket verisiyle ilgili bir soru yazıp ANALİZ ET'e bas.",
    chatTitle: 'STATEFOLD AI CHATBOT',
    chatClear: 'TEMİZLE',
    chatPh: 'Mesajını yaz...',
    chatSend: 'GÖNDER',
    chatEmpty: 'Herhangi bir soru yaz — Türkçe veya İngilizce anında yanıtlar.',
    defaultCodeQ: 'Bu koddaki tüm güvenlik, mantık ve bellek hatalarını satır satır bul, önem derecesini ve kesin çözümünü raporla.'
  },
  en: {
    tFinance: '1. FINANCE & LIVE HN',
    tCode: '2. CODE BUG FINDER',
    tCompany: '3. COMPANY DATASET',
    tChat: '4. CHATBOT',
    hnPh: 'Write your rule or query (e.g. add AI stories from Hacker News to my memory)...',
    hnRun: 'START',
    hnPause: 'PAUSE',
    hnResume: 'RESUME',
    hnReset: 'RESET',
    hnMemTitle: 'MEMORY (+ ADD / − DROP)',
    hnEmpty: 'Write your automation rule above and press START.',
    codePh: 'Ask about this code (leave empty to auto-find all bugs)...',
    codeRun: 'FIND BUGS',
    codeSrcTitle: 'SOURCE CODE (MULTI-BUG)',
    codeRepTitle: 'BUG REPORT & MEMORY (+ / −)',
    codeEmpty: 'Press FIND BUGS or write a custom question above.',
    compPh: 'Ask any question about the company dataset...',
    compRun: 'ANALYZE',
    compSrcTitle: 'COMPANY DATASET (EDITABLE)',
    compRepTitle: 'ANALYSIS & MEMORY (+ / −)',
    compEmpty: 'Write a question above and press ANALYZE.',
    chatTitle: 'STATEFOLD AI CHATBOT',
    chatClear: 'CLEAR',
    chatPh: 'Type your message...',
    chatSend: 'SEND',
    chatEmpty: 'Ask anything — responds in English or Turkish.',
    defaultCodeQ: 'Find all security, logic, and memory bugs in this code, report severity and exact fix for each.'
  }
};

let lang = 'tr';
function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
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

// ── TAB 1: LIVE HN AUTOMATION ──────────────────────────────────────
let hnRunning = false;
let hnBusy = false;
let hnTimer = null;

function scheduleHn() {
  if (hnTimer) clearTimeout(hnTimer);
  if (!hnRunning) return;
  hnTimer = setTimeout(() => { if (hnRunning && !hnBusy) runHnTick(); }, 5500);
}

async function runHnTick() {
  if (hnBusy) return;
  const rule = document.getElementById('hnRule').value.trim();
  if (!rule) return;
  hnBusy = true;
  document.getElementById('hnRunBtn').disabled = true;
  document.getElementById('hnFeedMeta').textContent = '...';
  try {
    const res = await fetch('/v1/automate/tick', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ rule, lang })
    });
    const d = await res.json();
    if (!res.ok) throw new Error(d.detail || `HTTP ${res.status}`);

    const active = d.active || [];
    const dropped = d.dropped || [];
    const stories = d.live_stories || [];
    const activeIds = new Set(active.map(x => String(x.id)));

    document.getElementById('hnMeta').textContent = `${active.length} + · ${dropped.length} − · ${Math.round(d.latency_ms)}ms`;
    document.getElementById('hnFeedMeta').textContent = `#${d.cycle} · ${d.compression_ratio}×`;

    let html = [...active].reverse().map(m => `
      <div class="op-row add">
        <div class="op-top">
          <a class="op-text" href="${esc(m.url)}" target="_blank" rel="noopener">+ ${esc(m.fact)}</a>
          <span class="op-tag">+ ADD</span>
        </div>
        <div class="op-sub">${esc(m.title)}</div>
      </div>
    `).join('');
    html += dropped.slice(0, 10).map(dr => `
      <div class="op-row drop">
        <div class="op-top">
          <span class="op-text">− ${esc(dr.fact)}</span>
          <span class="op-tag">− ${esc(dr.reason)}</span>
        </div>
      </div>
    `).join('');
    document.getElementById('hnMemList').innerHTML = html || `<div class="empty">${esc(d.summary || '—')}</div>`;

    document.getElementById('hnFeedList').innerHTML = stories.map(s => {
      const m = activeIds.has(String(s.id));
      return `
        <a class="story ${m ? 'matched' : ''}" href="${esc(s.url)}" target="_blank" rel="noopener">
          <span class="story-title">${m ? '+ ' : ''}${esc(s.title)}</span>
          <span class="story-pts">${s.points} pts · ${s.comments}c</span>
        </a>
      `;
    }).join('');
  } catch (e) {
    document.getElementById('hnMemList').innerHTML = `<div class="op-row drop"><span class="op-text">${esc(e.message)}</span></div>`;
  } finally {
    hnBusy = false;
    document.getElementById('hnRunBtn').disabled = false;
    scheduleHn();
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
document.getElementById('hnResetBtn').addEventListener('click', async () => {
  hnRunning = false;
  if (hnTimer) clearTimeout(hnTimer);
  await fetch('/v1/automate/reset', { method: 'POST' });
  document.getElementById('hnMeta').textContent = '0 + · 0 −';
  document.getElementById('hnMemList').innerHTML = `<div class="empty">${esc(I18N[lang].hnEmpty)}</div>`;
});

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
