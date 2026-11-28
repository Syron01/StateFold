"""
StateFold — AI Architecture, Model Spec, Pipeline Tree & Product Roadmap Page.
Served at GET /architecture (and exported to docs/architecture.html for GitHub Pages).
Snow White · Zero Blue · Semantic +Green / -Red · TR/EN Switch.
"""

ARCHITECTURE_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>StateFold — AI Architecture &amp; Roadmap</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23111214'/%3E%3Ctext x='14' y='47' font-family='Arial Black,sans-serif' font-size='40' font-weight='900' fill='%23FFFFFF'%3ES%3C/text%3E%3Crect x='44' y='37' width='10' height='10' fill='%23FFFFFF'%3E%3C/rect%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#FFFFFF;
  --surf:#F5F6F8;
  --surf-hi:#EAECEF;
  --line:#D9DCE2;
  --ink:#111214;
  --muted:#5A5F69;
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
body{
  background:var(--bg);
  color:var(--ink);
  font-family:var(--sans);
  line-height:1.5;
  -webkit-font-smoothing:antialiased;
}
.page{
  max-width:1320px;
  margin:0 auto;
  padding:28px 32px 64px;
  display:flex;
  flex-direction:column;
  gap:32px;
}
.topbar{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:16px;
  padding-bottom:18px;
  border-bottom:2px solid var(--line);
}
.brand{
  display:flex;
  align-items:baseline;
  gap:14px;
}
.logo{
  font-family:var(--display);
  font-size:34px;
  letter-spacing:-.04em;
  color:var(--ink);
  text-decoration:none;
}
.logo-dot{
  display:inline-block;
  width:9px;
  height:9px;
  background:var(--ink);
  margin-left:3px;
}
.badge{
  font-family:var(--mono);
  font-size:12.5px;
  font-weight:700;
  padding:5px 11px;
  border-radius:8px;
  background:var(--surf);
  border:2px solid var(--line);
  color:var(--ink);
  text-transform:uppercase;
}
.top-actions{
  display:flex;
  align-items:center;
  gap:12px;
}
.lang-switch{
  display:inline-flex;
  background:var(--surf);
  border:2px solid var(--line);
  border-radius:10px;
  padding:3px;
  gap:3px;
}
.lang-btn{
  border:none;
  background:transparent;
  color:var(--muted);
  font-family:var(--mono);
  font-size:13.5px;
  font-weight:700;
  padding:7px 14px;
  border-radius:7px;
  cursor:pointer;
}
.lang-btn.active{background:var(--ink);color:#FFFFFF}
.back-btn{
  height:42px;
  padding:0 18px;
  border-radius:10px;
  border:2px solid var(--ink);
  background:var(--ink);
  color:#FFFFFF;
  font-family:var(--mono);
  font-size:13px;
  font-weight:700;
  text-decoration:none;
  display:inline-flex;
  align-items:center;
  cursor:pointer;
}
.back-btn:hover{opacity:.88}

.hero{
  display:flex;
  flex-direction:column;
  gap:10px;
}
.hero h1{
  font-family:var(--display);
  font-size:40px;
  line-height:1.1;
  letter-spacing:-.03em;
}
.hero p{
  font-size:18px;
  font-weight:600;
  color:var(--muted);
  max-width:860px;
}

.section-title{
  font-family:var(--mono);
  font-size:14px;
  font-weight:700;
  letter-spacing:.08em;
  text-transform:uppercase;
  color:var(--muted);
  margin-bottom:14px;
}

/* MODEL SPECS GRID */
.spec-grid{
  display:grid;
  grid-template-columns:repeat(3,1fr);
  gap:16px;
}
@media(max-width:960px){.spec-grid{grid-template-columns:1fr}}
.spec-card{
  background:var(--surf);
  border:2px solid var(--line);
  border-radius:16px;
  padding:20px 22px;
  display:flex;
  flex-direction:column;
  gap:8px;
}
.spec-k{
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
  color:var(--muted);
  text-transform:uppercase;
}
.spec-v{
  font-family:var(--mono);
  font-size:22px;
  font-weight:700;
  color:var(--ink);
  word-break:break-word;
}
.spec-d{
  font-size:14.5px;
  font-weight:600;
  color:var(--muted);
}

/* INTERACTIVE ARCHITECTURE TREE */
.tree-box{
  background:var(--surf);
  border:2px solid var(--line);
  border-radius:18px;
  padding:28px;
  display:flex;
  flex-direction:column;
  align-items:center;
  gap:0;
}
.tree-node{
  width:100%;
  max-width:760px;
  background:#FFFFFF;
  border:2px solid var(--ink);
  border-radius:14px;
  padding:18px 22px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:16px;
}
.tree-node-title{
  font-family:var(--mono);
  font-size:15px;
  font-weight:700;
  color:var(--ink);
}
.tree-node-desc{
  font-size:14.5px;
  font-weight:600;
  color:var(--muted);
  margin-top:4px;
}
.tree-pill{
  flex-shrink:0;
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
  padding:5px 10px;
  border-radius:7px;
  background:var(--ink);
  color:#FFFFFF;
}
.tree-stem{
  width:3px;
  height:28px;
  background:var(--ink);
}
.tree-branches{
  width:100%;
  max-width:1020px;
  display:grid;
  grid-template-columns:repeat(3,1fr);
  gap:16px;
  position:relative;
  padding-top:24px;
}
.tree-branches::before{
  content:'';
  position:absolute;
  top:0;
  left:16.66%;
  right:16.66%;
  height:3px;
  background:var(--ink);
}
@media(max-width:860px){
  .tree-branches{grid-template-columns:1fr;padding-top:16px}
  .tree-branches::before{display:none}
}
.branch-card{
  background:#FFFFFF;
  border:2px solid var(--line);
  border-radius:14px;
  padding:16px 18px;
  position:relative;
}
.branch-card::before{
  content:'';
  position:absolute;
  top:-24px;
  left:50%;
  width:3px;
  height:24px;
  background:var(--ink);
}
@media(max-width:860px){.branch-card::before{display:none}}
.branch-card.add{background:var(--add-bg);border-color:var(--add-bd);border-left:6px solid var(--add)}
.branch-card.drop{background:var(--drop-bg);border-color:var(--drop-bd);border-left:6px solid var(--drop)}
.branch-title{
  font-family:var(--mono);
  font-size:14px;
  font-weight:700;
  margin-bottom:6px;
}
.branch-card.add .branch-title{color:var(--add)}
.branch-card.drop .branch-title{color:var(--drop)}
.branch-desc{
  font-size:14px;
  font-weight:600;
  color:var(--ink);
}

/* ROADMAP TREE */
.roadmap{
  display:grid;
  grid-template-columns:repeat(4,1fr);
  gap:16px;
}
@media(max-width:960px){.roadmap{grid-template-columns:1fr}}
.rm-card{
  background:#FFFFFF;
  border:2px solid var(--line);
  border-radius:16px;
  padding:20px;
  display:flex;
  flex-direction:column;
  gap:10px;
}
.rm-card.done{border-color:var(--add-bd);background:var(--add-bg)}
.rm-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
}
.rm-phase{
  font-family:var(--mono);
  font-size:12.5px;
  font-weight:700;
  color:var(--muted);
}
.rm-status{
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  padding:4px 9px;
  border-radius:6px;
  background:var(--ink);
  color:#FFFFFF;
}
.rm-card.done .rm-status{background:var(--add)}
.rm-title{
  font-size:18px;
  font-weight:800;
  color:var(--ink);
}
.rm-list{
  list-style:none;
  display:flex;
  flex-direction:column;
  gap:6px;
  font-size:14px;
  font-weight:600;
  color:var(--muted);
}
.rm-list li::before{
  content:'+ ';
  font-family:var(--mono);
  font-weight:700;
  color:var(--ink);
}
.rm-card.done .rm-list li::before{color:var(--add)}
</style>
</head>
<body>
<div class="page">
  <header class="topbar">
    <div class="brand">
      <a class="logo" href="./">StateFold<span class="logo-dot"></span></a>
      <span class="badge" id="hdrBadge">AI MİMARİSİ &amp; ROADMAP</span>
    </div>
    <div class="top-actions">
      <div class="lang-switch">
        <button class="lang-btn active" data-lang="tr">TR</button>
        <button class="lang-btn" data-lang="en">EN</button>
      </div>
      <a class="back-btn" href="./" id="backBtn">← PANEL</a>
    </div>
  </header>

  <section class="hero">
    <h1 id="heroTitle">StateFold AI Sistemi Nasıl Çalışır?</h1>
    <p id="heroSub">10.000+ satırlık ham ve bozuk veri akışlarını 1.000×–5.600× sıkıştırıp gerçek yerel AI modeliyle yeşil + ADD / kırmızı − DROP kalıcı hafızaya dönüştüren mimari, model özellikleri ve ürün yol haritası.</p>
  </section>

  <!-- 1. MODEL & RUNTIME SPECS -->
  <section>
    <div class="section-title" id="secModel">1. MODEL &amp; ÇALIŞMA MOTORU</div>
    <div class="spec-grid">
      <div class="spec-card">
        <span class="spec-k" id="kModel">AKTİF AI MODELİ</span>
        <span class="spec-v">dripfore-turboX-q3km</span>
        <span class="spec-d" id="dModel">3-bit quantize (Q3_K_M) GGUF yerel dil modeli. Hazır cevap değil, her soruya gerçek çıkarım üretir.</span>
      </div>
      <div class="spec-card">
        <span class="spec-k" id="kVram">DÜŞÜK VRAM HİBRİT MOTOR</span>
        <span class="spec-v">Vulkan GPU + CPU Embd</span>
        <span class="spec-d" id="dVram">llama.cpp sunucusu (-ngl 99, Q4_0 KV önbellek, token_embd + PLE CPU'da). 8GB GPU'da ~3.8 GB VRAM boş kalır.</span>
      </div>
      <div class="spec-card">
        <span class="spec-k" id="kSpeed">HIZ &amp; SIKIŞTIRMA</span>
        <span class="spec-v">44.5 tok/s · 2,000×+</span>
        <span class="spec-d" id="dSpeed">2M karaktere kadar ham veri kabul eder; Pre-Fold + strict JSON şemasıyla yüksek hızda çalışır.</span>
      </div>
      <div class="spec-card">
        <span class="spec-k" id="kDb">KALICI HAFIZA VERİTABANI</span>
        <span class="spec-v">SQLite WAL Ledger</span>
        <span class="spec-d" id="dDb">Her + ADD / − DROP kararı ve bulut API $ tasarrufu data/statefold.db içine kalıcı yazılır.</span>
      </div>
      <div class="spec-card">
        <span class="spec-k" id="kApi">ÜRETİM API &amp; GÜVENLİK</span>
        <span class="spec-v">FastAPI v3 · JSON Only</span>
        <span class="spec-d" id="dApi">X-Request-ID, X-Latency-Ms, opsiyonel Bearer API Key, IP rate-limit ve tek tık JSON dışa aktarma.</span>
      </div>
      <div class="spec-card">
        <span class="spec-k" id="kLang">ÇOK DİLLİ ÇIKARIM</span>
        <span class="spec-v">TR / EN Otomatik</span>
        <span class="spec-d" id="dLang">Finans/Dataset, Kod Hata Bulucu, Şirket Verisi ve Chatbot sekmelerinde kullanıcı diline birebir uyum sağlar.</span>
      </div>
    </div>
  </section>

  <!-- 2. ARCHITECTURE TREE -->
  <section>
    <div class="section-title" id="secTree">2. SİSTEM MİMARİ AĞACI (VERİ AKIŞI)</div>
    <div class="tree-box">
      <div class="tree-node">
        <div>
          <div class="tree-node-title" id="n1t">GİRDİ: 10.240+ SATIR HAM VERİ AKIŞI</div>
          <div class="tree-node-desc" id="n1d">Bozuk JSON, tekrarlı CSV satırları, syslog gürültüsü, eski ve yeni çelişkili kayıtlar (~1.2M karakter).</div>
        </div>
        <span class="tree-pill">RAW STREAM</span>
      </div>
      <div class="tree-stem"></div>

      <div class="tree-node">
        <div>
          <div class="tree-node-title" id="n2t">KATMAN 1: PRE-FOLD MOTORU (statefold/prefold.py)</div>
          <div class="tree-node-desc" id="n2d">Gürültü ve tekrarları milisaniyede temizler; IDF + sayısal yoğunluk + kronoloji sırasıyla saf sinyalleri seçer.</div>
        </div>
        <span class="tree-pill">99.8% NOISE CUT</span>
      </div>
      <div class="tree-stem"></div>

      <div class="tree-node">
        <div>
          <div class="tree-node-title" id="n3t">KATMAN 2: YEREL AI ÇIKARIMI (dripfore-turboX-q3km)</div>
          <div class="tree-node-desc" id="n3d">Strict JSON Schema + kurtarma parser ile güncel gerçekleri ayırır, eski/çelişkili kayıtları tespit eder.</div>
        </div>
        <span class="tree-pill">44.5 TOK/S</span>
      </div>
      <div class="tree-stem"></div>

      <div class="tree-branches">
        <div class="branch-card add">
          <div class="branch-title" id="b1t">+ ADD · DOĞRULANMIŞ HAFIZA</div>
          <div class="branch-desc" id="b1d">En güncel gerçekler yeşil + ADD olarak aktif hafızaya ve SQLite defterine eklenir.</div>
        </div>
        <div class="branch-card drop">
          <div class="branch-title" id="b2t">− DROP · ESKİ / ÇELİŞKİLİ KAYIT</div>
          <div class="branch-desc" id="b2d">Geçerliliğini yitiren fiyat, sürüm veya yetki kayıtları kırmızı üstü çizili − DROP ile düşürülür.</div>
        </div>
        <div class="branch-card">
          <div class="branch-title" id="b3t">SQLITE WAL + TELEMETRİ &amp; EXPORT</div>
          <div class="branch-desc" id="b3d">Toplam sıkıştırma oranı, bulut API $ tasarrufu ve tüm hafıza defteri /v1/memory/export ile dışa aktarılır.</div>
        </div>
      </div>
    </div>
  </section>

  <!-- 3. PRODUCT ROADMAP -->
  <section>
    <div class="section-title" id="secRoad">3. STARTUP ÜRÜN ROADMAP AĞACI</div>
    <div class="roadmap">
      <div class="rm-card done">
        <div class="rm-head"><span class="rm-phase">FAZ 01</span><span class="rm-status" id="s1">TAMAMLANDI</span></div>
        <div class="rm-title" id="r1t">Çekirdek Yerel AI &amp; Düşük VRAM</div>
        <ul class="rm-list" id="r1l">
          <li>dripfore-turboX-q3km GGUF entegrasyonu</li>
          <li>Vulkan GPU + CPU Embd + Q4_0 KV</li>
          <li>Tek tık başlat.bat / port 7870</li>
        </ul>
      </div>
      <div class="rm-card done">
        <div class="rm-head"><span class="rm-phase">FAZ 02</span><span class="rm-status" id="s2">TAMAMLANDI</span></div>
        <div class="rm-title" id="r2t">Pre-Fold &amp; Semantik Diff</div>
        <ul class="rm-list" id="r2l">
          <li>10.240+ satır ham gürültü ayıklama</li>
          <li>Yeşil + ADD / Kırmızı − DROP defteri</li>
          <li>Kesintisiz sürekli otomasyon döngüsü</li>
        </ul>
      </div>
      <div class="rm-card done">
        <div class="rm-head"><span class="rm-phase">FAZ 03</span><span class="rm-status" id="s3">TAMAMLANDI</span></div>
        <div class="rm-title" id="r3t">Startup Alt Yapısı &amp; 4 Sekme</div>
        <ul class="rm-list" id="r3l">
          <li>Kalıcı SQLite WAL veritabanı</li>
          <li>Rate-limit, API Key &amp; JSON Export</li>
          <li>Kod Hata Bulucu, Şirket Verisi, Chatbot</li>
        </ul>
      </div>
      <div class="rm-card">
        <div class="rm-head"><span class="rm-phase">FAZ 04</span><span class="rm-status" id="s4">SIRADAKİ</span></div>
        <div class="rm-title" id="r4t">Kurumsal Bulut &amp; Agent SDK</div>
        <ul class="rm-list" id="r4l">
          <li>Python / TypeScript StateFold SDK</li>
          <li>Çoklu ajan paylaşımlı hafıza senkronu</li>
          <li>Kurumsal Webhook &amp; Slack/ERP bağlayıcı</li>
        </ul>
      </div>
    </div>
  </section>
</div>

<script>
const COPY = {
  tr: {
    hdrBadge: 'AI MİMARİSİ & ROADMAP',
    backBtn: '← PANEL',
    heroTitle: 'StateFold AI Sistemi Nasıl Çalışır?',
    heroSub: '10.000+ satırlık ham ve bozuk veri akışlarını 1.000×–5.600× sıkıştırıp gerçek yerel AI modeliyle yeşil + ADD / kırmızı − DROP kalıcı hafızaya dönüştüren mimari, model özellikleri ve ürün yol haritası.',
    secModel: '1. MODEL & ÇALIŞMA MOTORU',
    kModel: 'AKTİF AI MODELİ',
    dModel: '3-bit quantize (Q3_K_M) GGUF yerel dil modeli. Hazır cevap değil, her soruya gerçek çıkarım üretir.',
    kVram: 'DÜŞÜK VRAM HİBRİT MOTOR',
    dVram: "llama.cpp sunucusu (-ngl 99, Q4_0 KV önbellek, token_embd + PLE CPU'da). 8GB GPU'da ~3.8 GB VRAM boş kalır.",
    kSpeed: 'HIZ & SIKIŞTIRMA',
    dSpeed: '2M karaktere kadar ham veri kabul eder; Pre-Fold + strict JSON şemasıyla yüksek hızda çalışır.',
    kDb: 'KALICI HAFIZA VERİTABANI',
    dDb: 'Her + ADD / − DROP kararı ve bulut API $ tasarrufu data/statefold.db içine kalıcı yazılır.',
    kApi: 'ÜRETİM API & GÜVENLİK',
    dApi: 'X-Request-ID, X-Latency-Ms, opsiyonel Bearer API Key, IP rate-limit ve tek tık JSON dışa aktarma.',
    kLang: 'ÇOK DİLLİ ÇIKARIM',
    dLang: 'Finans/Dataset, Kod Hata Bulucu, Şirket Verisi ve Chatbot sekmelerinde kullanıcı diline birebir uyum sağlar.',
    secTree: '2. SİSTEM MİMARİ AĞACI (VERİ AKIŞI)',
    n1t: 'GİRDİ: 10.240+ SATIR HAM VERİ AKIŞI',
    n1d: 'Bozuk JSON, tekrarlı CSV satırları, syslog gürültüsü, eski ve yeni çelişkili kayıtlar (~1.2M karakter).',
    n2t: 'KATMAN 1: PRE-FOLD MOTORU (statefold/prefold.py)',
    n2d: 'Gürültü ve tekrarları milisaniyede temizler; IDF + sayısal yoğunluk + kronoloji sırasıyla saf sinyalleri seçer.',
    n3t: 'KATMAN 2: YEREL AI ÇIKARIMI (dripfore-turboX-q3km)',
    n3d: 'Strict JSON Schema + kurtarma parser ile güncel gerçekleri ayırır, eski/çelişkili kayıtları tespit eder.',
    b1t: '+ ADD · DOĞRULANMIŞ HAFIZA',
    b1d: 'En güncel gerçekler yeşil + ADD olarak aktif hafızaya ve SQLite defterine eklenir.',
    b2t: '− DROP · ESKİ / ÇELİŞKİLİ KAYIT',
    b2d: 'Geçerliliğini yitiren fiyat, sürüm veya yetki kayıtları kırmızı üstü çizili − DROP ile düşürülür.',
    b3t: 'SQLITE WAL + TELEMETRİ & EXPORT',
    b3d: 'Toplam sıkıştırma oranı, bulut API $ tasarrufu ve tüm hafıza defteri /v1/memory/export ile dışa aktarılır.',
    secRoad: '3. STARTUP ÜRÜN ROADMAP AĞACI',
    s1: 'TAMAMLANDI', s2: 'TAMAMLANDI', s3: 'TAMAMLANDI', s4: 'SIRADAKİ',
    r1t: 'Çekirdek Yerel AI & Düşük VRAM',
    r1l: ['dripfore-turboX-q3km GGUF entegrasyonu','Vulkan GPU + CPU Embd + Q4_0 KV','Tek tık başlat.bat / port 7870'],
    r2t: 'Pre-Fold & Semantik Diff',
    r2l: ['10.240+ satır ham gürültü ayıklama','Yeşil + ADD / Kırmızı − DROP defteri','Kesintisiz sürekli otomasyon döngüsü'],
    r3t: 'Startup Alt Yapısı & 4 Sekme',
    r3l: ['Kalıcı SQLite WAL veritabanı','Rate-limit, API Key & JSON Export','Kod Hata Bulucu, Şirket Verisi, Chatbot'],
    r4t: 'Kurumsal Bulut & Agent SDK',
    r4l: ['Python / TypeScript StateFold SDK','Çoklu ajan paylaşımlı hafıza senkronu','Kurumsal Webhook & Slack/ERP bağlayıcı']
  },
  en: {
    hdrBadge: 'AI ARCHITECTURE & ROADMAP',
    backBtn: '← DASHBOARD',
    heroTitle: 'How Does the StateFold AI Engine Work?',
    heroSub: 'Architecture tree, local model specifications, and startup roadmap behind compressing 10,000+ raw messy rows by 1,000×–5,600× into a persistent green + ADD / red − DROP memory ledger.',
    secModel: '1. MODEL & RUNTIME ENGINE',
    kModel: 'ACTIVE AI MODEL',
    dModel: '3-bit quantized (Q3_K_M) local GGUF model. Zero canned responses — real inference on any query.',
    kVram: 'LOW-VRAM HYBRID RUNTIME',
    dVram: 'llama.cpp server (-ngl 99, Q4_0 KV cache, token_embd + PLE on CPU). Leaves ~3.8 GB VRAM free on 8GB GPUs.',
    kSpeed: 'THROUGHPUT & COMPRESSION',
    dSpeed: 'Accepts up to 2M raw characters; combines Pre-Fold distillation with strict JSON schema output.',
    kDb: 'PERSISTENT MEMORY STORE',
    dDb: 'Every + ADD / − DROP decision and cloud API $ savings is durably stored in data/statefold.db (SQLite WAL).',
    kApi: 'PRODUCTION API & SECURITY',
    dApi: 'X-Request-ID, X-Latency-Ms, optional Bearer API Key, IP rate-limiting, and 1-click JSON snapshot export.',
    kLang: 'BILINGUAL INFERENCE',
    dLang: 'Matches user language automatically across Finance/Dataset, Code Bug Finder, Company Data, and Chatbot.',
    secTree: '2. SYSTEM ARCHITECTURE TREE (DATA PIPELINE)',
    n1t: 'INPUT: 10,240+ RAW MESSY STREAM ROWS',
    n1d: 'Corrupted JSON, duplicate CSV rows, syslog noise, and conflicting old vs. updated records (~1.2M chars).',
    n2t: 'LAYER 1: PRE-FOLD ENGINE (statefold/prefold.py)',
    n2d: 'Strips noise and duplicates in milliseconds; ranks true signals by IDF, numeric density, and chronology.',
    n3t: 'LAYER 2: LOCAL AI INFERENCE (dripfore-turboX-q3km)',
    n3d: 'Strict JSON Schema + salvage parser separates latest verified facts from superseded/outdated records.',
    b1t: '+ ADD · VERIFIED MEMORY',
    b1d: 'Latest verified facts are committed as green + ADD into active memory and the SQLite ledger.',
    b2t: '− DROP · SUPERSEDED / OUTDATED',
    b2d: 'Outdated prices, versions, or revoked credentials are struck through in red as − DROP.',
    b3t: 'SQLITE WAL + TELEMETRY & EXPORT',
    b3d: 'Cumulative compression ratio, cloud API $ saved, and full ledger exported via /v1/memory/export.',
    secRoad: '3. STARTUP PRODUCT ROADMAP TREE',
    s1: 'SHIPPED', s2: 'SHIPPED', s3: 'SHIPPED', s4: 'NEXT',
    r1t: 'Core Local AI & Low VRAM',
    r1l: ['dripfore-turboX-q3km GGUF integration','Vulkan GPU + CPU Embd + Q4_0 KV','1-click launcher / port 7870'],
    r2t: 'Pre-Fold & Semantic Diff',
    r2l: ['10,240+ raw noise row distillation','Green + ADD / Red − DROP ledger','Continuous non-stop automation loop'],
    r3t: 'Startup Infra & 4-Tab Suite',
    r3l: ['Persistent SQLite WAL database','Rate-limit, API Key & JSON Export','Code Bug Finder, Company Data, Chatbot'],
    r4t: 'Enterprise Cloud & Agent SDK',
    r4l: ['Python / TypeScript StateFold SDK','Multi-agent shared memory sync','Enterprise Webhooks & Slack/ERP connectors']
  }
};

function setLang(l) {
  const c = COPY[l] || COPY.tr;
  document.querySelectorAll('.lang-btn').forEach(b => b.classList.toggle('active', b.dataset.lang === l));
  for (const [k, v] of Object.entries(c)) {
    const el = document.getElementById(k);
    if (!el) continue;
    if (Array.isArray(v)) {
      el.innerHTML = v.map(x => `<li>${x}</li>`).join('');
    } else {
      el.textContent = v;
    }
  }
}
document.querySelectorAll('.lang-btn').forEach(b => b.addEventListener('click', () => setLang(b.dataset.lang)));
</script>
</body>
</html>
"""
