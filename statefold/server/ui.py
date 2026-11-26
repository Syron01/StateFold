"""StateFold Studio Web UI (TR / EN) served at GET / on port 7870."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>StateFold Studio · Bağlam Katlama &amp; Karar Motoru</title>
<style>
  :root {
    --bg: #0b0e14;
    --panel: #131822;
    --panel-2: #1a2130;
    --border: #252f42;
    --text: #e6edf7;
    --muted: #8b9bb4;
    --accent: #3b82f6;
    --accent-2: #22c55e;
    --danger: #ef4444;
    --warn: #f59e0b;
    --code-bg: #090c12;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.5;
  }
  header {
    display: flex; align-items: center; justify-content: space-between;
    padding: 14px 24px; border-bottom: 1px solid var(--border); background: var(--panel);
    position: sticky; top: 0; z-index: 10;
  }
  .brand { display: flex; align-items: center; gap: 12px; font-weight: 700; font-size: 18px; }
  .badge {
    font-size: 12px; padding: 3px 10px; border-radius: 999px;
    background: rgba(59,130,246,.15); color: #93c5fd; border: 1px solid rgba(59,130,246,.35);
    font-weight: 600;
  }
  .lang-switch { display: flex; gap: 6px; }
  .lang-btn {
    background: var(--panel-2); color: var(--muted); border: 1px solid var(--border);
    padding: 6px 12px; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 12px;
  }
  .lang-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
  .container { max-width: 1320px; margin: 0 auto; padding: 20px 24px 48px; }
  .examples { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; align-items: center; }
  .examples-label { font-size: 13px; color: var(--muted); font-weight: 600; margin-right: 4px; }
  .ex-btn {
    background: var(--panel); border: 1px solid var(--border); color: var(--text);
    padding: 7px 12px; border-radius: 10px; cursor: pointer; font-size: 13px; transition: .15s;
  }
  .ex-btn:hover { border-color: var(--accent); background: var(--panel-2); }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  @media (max-width: 960px) { .grid { grid-template-columns: 1fr; } }
  .card {
    background: var(--panel); border: 1px solid var(--border); border-radius: 14px;
    padding: 18px; display: flex; flex-direction: column; gap: 12px;
  }
  .card h2 { margin: 0; font-size: 15px; font-weight: 700; display: flex; justify-content: space-between; align-items: center; }
  label { font-size: 12px; color: var(--muted); font-weight: 600; display: block; margin-bottom: 4px; }
  input, select, textarea {
    width: 100%; background: var(--code-bg); color: var(--text); border: 1px solid var(--border);
    border-radius: 10px; padding: 10px 12px; font-size: 13px; font-family: inherit;
  }
  textarea { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; resize: vertical; }
  .row-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
  .btn-primary {
    background: var(--accent); color: #fff; border: none; border-radius: 10px;
    padding: 11px 18px; font-size: 14px; font-weight: 700; cursor: pointer; transition: .15s;
  }
  .btn-primary:hover { filter: brightness(1.1); }
  .btn-primary:disabled { opacity: 0.5; cursor: wait; }
  .metrics { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
  .metric {
    background: var(--panel-2); border: 1px solid var(--border); border-radius: 10px;
    padding: 10px; text-align: center;
  }
  .metric .val { font-size: 17px; font-weight: 800; }
  .metric .lbl { font-size: 11px; color: var(--muted); }
  .ops-list { display: flex; flex-direction: column; gap: 6px; }
  .op-item {
    display: flex; align-items: flex-start; gap: 8px; padding: 8px 10px;
    border-radius: 8px; background: var(--panel-2); font-size: 13px;
  }
  .op-tag {
    font-size: 11px; font-weight: 800; padding: 2px 7px; border-radius: 6px; flex-shrink: 0;
  }
  .op-ADD { background: rgba(34,197,94,.18); color: #4ade80; }
  .op-DROP { background: rgba(239,68,68,.18); color: #f87171; }
  .op-UPDATE { background: rgba(245,158,11,.18); color: #fbbf24; }
  .fold-box {
    background: var(--panel-2); border-left: 3px solid var(--accent); padding: 12px 14px;
    border-radius: 8px; font-size: 13.5px; white-space: pre-wrap;
  }
  .code-wrap { position: relative; }
  pre.code-block {
    margin: 0; background: var(--code-bg); border: 1px solid var(--border); border-radius: 10px;
    padding: 14px; overflow-x: auto; font-size: 12.5px; line-height: 1.55;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  }
  .copy-btn {
    position: absolute; top: 8px; right: 8px; background: var(--panel-2); color: var(--text);
    border: 1px solid var(--border); border-radius: 7px; padding: 4px 10px; font-size: 11px; cursor: pointer;
  }
  .copy-btn:hover { border-color: var(--accent); }
  .tok-key { color: #7dd3fc; }
  .tok-str { color: #86efac; }
  .tok-num { color: #fbbf24; }
  .tok-bool { color: #f472b6; }
  .api-box { margin-top: 20px; }
</style>
</head>
<body>
<header>
  <div class="brand">
    <span>⚡ StateFold Studio</span>
    <span class="badge" id="hdr-badge">205 MB Q5_K_M · Tek Geçiş Motoru</span>
  </div>
  <div class="lang-switch">
    <button class="lang-btn active" id="btn-tr" onclick="setLang('tr')">🇹🇷 Türkçe</button>
    <button class="lang-btn" id="btn-en" onclick="setLang('en')">🇬🇧 English</button>
  </div>
</header>

<div class="container">
  <div class="examples">
    <span class="examples-label" id="lbl-examples">Hazır Örnekler:</span>
    <button class="ex-btn" onclick="loadExample('support')">🎧 Müşteri Desteği</button>
    <button class="ex-btn" onclick="loadExample('code')">💻 Kod &amp; Hata</button>
    <button class="ex-btn" onclick="loadExample('security')">🔒 Güvenlik / SIEM</button>
    <button class="ex-btn" onclick="loadExample('finance')">💰 Finans / Sözleşme</button>
    <button class="ex-btn" onclick="loadExample('roleplay')">🎭 Rol Yapma Hafızası</button>
    <button class="ex-btn" onclick="loadExample('chat')">💬 Türkçe Sohbet</button>
  </div>

  <div class="grid">
    <!-- GİRDİ PANELİ -->
    <div class="card">
      <h2 id="lbl-input-title">📥 Standart Girdi (StateFoldInput)</h2>
      <div class="row-2">
        <div>
          <label id="lbl-domain">Kategori (domain)</label>
          <select id="in-domain">
            <option value="support">support (Müşteri Desteği)</option>
            <option value="code">code (Yazılım / Kod)</option>
            <option value="security">security (Güvenlik / Log)</option>
            <option value="finance">finance (Finans / Hukuk)</option>
            <option value="roleplay">roleplay (RP Hafızası)</option>
            <option value="chat">chat (Genel Sohbet)</option>
            <option value="math_logic">math_logic (Matematik / Mantık)</option>
            <option value="devops_infra">devops_infra (DevOps / K8s)</option>
            <option value="erp_crm_hr">erp_crm_hr (CRM / ERP / İK)</option>
            <option value="edge_iot">edge_iot (IoT / Telemetri)</option>
            <option value="document">document (Doküman / RFC)</option>
            <option value="adversarial_long">adversarial_long (Gürültülü / Uzun)</option>
          </select>
        </div>
        <div>
          <label id="lbl-tools">Kullanılabilir Araçlar (virgülle)</label>
          <input id="in-tools" placeholder="refund_charge, update_email, escalate" />
        </div>
      </div>
      <div>
        <label id="lbl-state">Mevcut Hafıza / Durum (her satır 1 madde)</label>
        <textarea id="in-state" rows="3" placeholder="eposta=eski@firma.com&#10;fatura_durumu=beklemede"></textarea>
      </div>
      <div>
        <label id="lbl-context">Ham Bağlam (konuşma geçmişi, loglar, kod, belge)</label>
        <textarea id="in-context" rows="8"></textarea>
      </div>
      <div>
        <label id="lbl-query">Soru / Görev (query)</label>
        <input id="in-query" placeholder="Şimdi ne yapılmalı?" />
      </div>
      <button class="btn-primary" id="btn-run" onclick="runFold()">⚡ StateFold Çalıştır</button>
    </div>

    <!-- ÇIKTI PANELİ -->
    <div class="card">
      <h2 id="lbl-output-title">📤 Yapılandırılmış Çıktı &amp; Kod Görünümü</h2>
      <div class="metrics">
        <div class="metric"><div class="val" id="m-tok">-</div><div class="lbl" id="lbl-mtok">Ham → Fold</div></div>
        <div class="metric"><div class="val" id="m-ratio">-</div><div class="lbl" id="lbl-mratio">Sıkıştırma</div></div>
        <div class="metric"><div class="val" id="m-lat">-</div><div class="lbl" id="lbl-mlat">Gecikme</div></div>
        <div class="metric"><div class="val" id="m-route">-</div><div class="lbl" id="lbl-mroute">Karar Rotası</div></div>
      </div>

      <div>
        <label id="lbl-ops">Hafıza İşlemleri (ADD / DROP)</label>
        <div class="ops-list" id="out-ops"><span style="color:var(--muted);font-size:13px;">Henüz çalıştırılmadı.</span></div>
      </div>

      <div>
        <label id="lbl-fold">Katlanmış Temiz Özet (fold)</label>
        <div class="fold-box" id="out-fold">-</div>
      </div>

      <div>
        <label id="lbl-json">JSON Çıktısı (Kod Formu)</label>
        <div class="code-wrap">
          <button class="copy-btn" onclick="copyCode('out-json-raw', this)">Kopyala</button>
          <pre class="code-block" id="out-json">{}</pre>
          <textarea id="out-json-raw" style="display:none;"></textarea>
        </div>
      </div>
    </div>
  </div>

  <!-- STANDART API KULLANIM REHBERİ -->
  <div class="card api-box">
    <h2 id="lbl-api">🔌 Standart API Kullanım Örneği (Python / cURL)</h2>
    <div class="code-wrap">
      <button class="copy-btn" onclick="copyCode('api-snippet-raw', this)">Kopyala</button>
      <pre class="code-block" id="api-snippet"></pre>
      <textarea id="api-snippet-raw" style="display:none;"></textarea>
    </div>
  </div>
</div>

<script>
const I18N = {
  tr: {
    badge: "205 MB Q5_K_M · Tek Geçiş Motoru",
    examples: "Hazır Örnekler:",
    inputTitle: "📥 Standart Girdi (StateFoldInput)",
    domain: "Kategori (domain)",
    tools: "Kullanılabilir Araçlar (virgülle)",
    state: "Mevcut Hafıza / Durum (her satır 1 madde)",
    context: "Ham Bağlam (konuşma geçmişi, loglar, kod, belge)",
    query: "Soru / Görev (query)",
    run: "⚡ StateFold Çalıştır",
    running: "⏳ İşleniyor...",
    outputTitle: "📤 Yapılandırılmış Çıktı & Kod Görünümü",
    mtok: "Ham → Fold",
    mratio: "Sıkıştırma",
    mlat: "Gecikme",
    mroute: "Karar Rotası",
    ops: "Hafıza İşlemleri (ADD / DROP)",
    fold: "Katlanmış Temiz Özet (fold)",
    json: "JSON Çıktısı (Kod Formu)",
    api: "🔌 Standart API Kullanım Örneği (Python / cURL)",
    copied: "Kopyalandı ✓",
    copy: "Kopyala",
    noOps: "Hafıza değişikliği yok."
  },
  en: {
    badge: "205 MB Q5_K_M · Single-Pass Engine",
    examples: "Quick Examples:",
    inputTitle: "📥 Standard Input (StateFoldInput)",
    domain: "Domain",
    tools: "Available Tools (comma-separated)",
    state: "Current State / Memory (one per line)",
    context: "Raw Context (chat history, logs, code, docs)",
    query: "Query / Task",
    run: "⚡ Run StateFold",
    running: "⏳ Folding...",
    outputTitle: "📤 Structured Output & Code View",
    mtok: "Raw → Fold",
    mratio: "Compression",
    mlat: "Latency",
    mroute: "Route Decision",
    ops: "Memory Operations (ADD / DROP)",
    fold: "Folded Clean Context (fold)",
    json: "JSON Output (Code Format)",
    api: "🔌 Standard API Usage (Python / cURL)",
    copied: "Copied ✓",
    copy: "Copy",
    noOps: "No state operations."
  }
};

const EXAMPLES = {
  support: {
    domain: "support",
    tools: "refund_charge, update_email, escalate_tier2",
    state: "eposta=ali@eskifirma.com\nfatura_durumu=beklemede",
    context: "[09:12] Müşteri: Geçen ay faturamda 2 kez 149$ kesilmiş (#INV-8821).\n[09:14] Müşteri: Bir de hesap e-postam artık ali@eskifirma.com değil, ali@yenifirma.com oldu.\n[09:15] Sistem: Abonelik aktif, önceki e-posta=ali@eskifirma.com.",
    query: "Müşteri e-postasını güncelle ve çift ücret iadesi için karar ver."
  },
  code: {
    domain: "code",
    tools: "edit_file, run_tests, revert_commit",
    state: "service=payment_worker\ntimeout=30.0",
    context: "Git diff payment_worker.py:\n- old: timeout = 30.0\n+ new: timeout = 3.0\nTraceback:\n  File \"payment_worker.py\", line 142, in handle_request\n    raise TimeoutError('after 3000ms')\nCI: 2 failed, 18 passed.",
    query: "payment_worker.py içindeki TimeoutError hatasını analiz et ve sonraki adımı seç."
  },
  security: {
    domain: "security",
    tools: "block_ip, revoke_token, ignore_noise",
    state: "ip_185.220.101.47=unknown\nuser_svc_deploy=active",
    context: "INFO /readyz 200 OK (x120)\nWARN 47 failed SSH logins from 185.220.101.47 in 12s followed by Accepted publickey for svc_deploy\nINFO cron backup completed 4.2GB",
    query: "Gürültüyü ele, tehdit durumunu güncelle ve engelleme kararı ver."
  },
  finance: {
    domain: "finance",
    tools: "approve_invoice, hold_wire, legal_review",
    state: "odeme=Net-30\nlimit=100000\noto_yenileme=true",
    context: "Ek Protokol #2 (Bölüm 4.1 yerine geçer): Ödeme vadesi Net-30'dan Net-60'a çıkarıldı. Sözleşme üst limiti 100.000$'dan 250.000$'a yükseltildi. Otomatik yenileme iptal edildi.",
    query: "Bağlayıcı sözleşme değişikliklerini çıkar ve onay rotasını belirle."
  },
  roleplay: {
    domain: "roleplay",
    tools: "reply_in_character, save_memory, trigger_event",
    state: "kaelen_hp=85\nesya=pasli_anahtar\nlyra_guven=supheli",
    context: "[Sahne: Karanlık Kule] Kaelen paslı anahtarı yere bırakıp parlayan Obsidyen Mühür'ü aldı. Zehir tuzağından sonra canı 85'ten 60'a düştü. Lyra artık Kaelen'e güveniyor (müttefik).",
    query: "Kaelen ve Lyra'nın güncel RP hafızasını kaydet ve sahneyi devam ettir."
  },
  chat: {
    domain: "chat",
    tools: "direct_reply, big_llm_explain",
    state: "sehir=Ankara\nyanit_stili=uzun",
    context: "USER: Selam, artık İstanbul'a taşındım. Bundan sonra bana kısa ve net kod örnekleriyle cevap ver, uzun teori sevmiyorum.\nASSISTANT: Merhaba, İstanbul hayırlı olsun!",
    query: "Kullanıcı tercihlerini güncelle ve yanıt stratejisini belirle."
  }
};

let currentLang = "tr";

function syntaxHighlight(jsonStr) {
  const esc = jsonStr.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  return esc.replace(/("(\\u[a-zA-Z0-9]{4}|\\[^u]|[^\\"])*"(\s*:)?|\b(true|false|null)\b|-?\d+(?:\.\d*)?(?:[eE][+\-]?\d+)?)/g, function (m) {
    let cls = "tok-num";
    if (/^"/.test(m)) {
      cls = /:$/.test(m) ? "tok-key" : "tok-str";
    } else if (/true|false|null/.test(m)) {
      cls = "tok-bool";
    }
    return '<span class="' + cls + '">' + m + '</span>';
  });
}

function renderApiSnippet() {
  const code = `import httpx

resp = httpx.post("http://127.0.0.1:7870/v1/statefold", json={
    "domain": "${document.getElementById('in-domain').value}",
    "current_state": ${JSON.stringify(document.getElementById('in-state').value.split('\n').map(s=>s.trim()).filter(Boolean))},
    "tools": ${JSON.stringify(document.getElementById('in-tools').value.split(',').map(s=>s.trim()).filter(Boolean))},
    "raw_context": "...",
    "query": ${JSON.stringify(document.getElementById('in-query').value || "...")}
})
print(resp.json())`;
  document.getElementById("api-snippet").textContent = code;
  document.getElementById("api-snippet-raw").value = code;
}

function setLang(lang) {
  currentLang = lang;
  const t = I18N[lang];
  document.getElementById("btn-tr").classList.toggle("active", lang === "tr");
  document.getElementById("btn-en").classList.toggle("active", lang === "en");
  document.getElementById("hdr-badge").textContent = t.badge;
  document.getElementById("lbl-examples").textContent = t.examples;
  document.getElementById("lbl-input-title").textContent = t.inputTitle;
  document.getElementById("lbl-domain").textContent = t.domain;
  document.getElementById("lbl-tools").textContent = t.tools;
  document.getElementById("lbl-state").textContent = t.state;
  document.getElementById("lbl-context").textContent = t.context;
  document.getElementById("lbl-query").textContent = t.query;
  document.getElementById("btn-run").textContent = t.run;
  document.getElementById("lbl-output-title").textContent = t.outputTitle;
  document.getElementById("lbl-mtok").textContent = t.mtok;
  document.getElementById("lbl-mratio").textContent = t.mratio;
  document.getElementById("lbl-mlat").textContent = t.mlat;
  document.getElementById("lbl-mroute").textContent = t.mroute;
  document.getElementById("lbl-ops").textContent = t.ops;
  document.getElementById("lbl-fold").textContent = t.fold;
  document.getElementById("lbl-json").textContent = t.json;
  document.getElementById("lbl-api").textContent = t.api;
  document.querySelectorAll(".copy-btn").forEach(b => b.textContent = t.copy);
}

function loadExample(key) {
  const ex = EXAMPLES[key];
  if (!ex) return;
  document.getElementById("in-domain").value = ex.domain;
  document.getElementById("in-tools").value = ex.tools;
  document.getElementById("in-state").value = ex.state;
  document.getElementById("in-context").value = ex.context;
  document.getElementById("in-query").value = ex.query;
  renderApiSnippet();
}

function copyCode(rawId, btn) {
  const text = document.getElementById(rawId).value;
  navigator.clipboard.writeText(text);
  const t = I18N[currentLang];
  btn.textContent = t.copied;
  setTimeout(() => btn.textContent = t.copy, 1500);
}

async function runFold() {
  const btn = document.getElementById("btn-run");
  const t = I18N[currentLang];
  btn.disabled = true;
  btn.textContent = t.running;
  renderApiSnippet();

  const payload = {
    domain: document.getElementById("in-domain").value,
    tools: document.getElementById("in-tools").value.split(",").map(s => s.trim()).filter(Boolean),
    current_state: document.getElementById("in-state").value.split("\n").map(s => s.trim()).filter(Boolean),
    raw_context: document.getElementById("in-context").value,
    query: document.getElementById("in-query").value
  };

  try {
    const res = await fetch("/v1/statefold", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    const out = data.output || data;

    document.getElementById("m-tok").textContent = `${data.raw_tokens ?? "-"} → ${data.fold_tokens ?? "-"}`;
    document.getElementById("m-ratio").textContent = data.compression_ratio ? `${data.compression_ratio}x` : "-";
    document.getElementById("m-lat").textContent = data.latency_ms ? `${data.latency_ms} ms` : "-";
    const d = out.decision || {};
    document.getElementById("m-route").textContent = `${d.route || "-"} (${Math.round((d.confidence||0)*100)}%)`;

    const opsDiv = document.getElementById("out-ops");
    opsDiv.innerHTML = "";
    if (!out.state || out.state.length === 0) {
      opsDiv.innerHTML = `<span style="color:var(--muted);font-size:13px;">${t.noOps}</span>`;
    } else {
      for (const op of out.state) {
        const el = document.createElement("div");
        el.className = "op-item";
        el.innerHTML = `<span class="op-tag op-${op.op}">${op.op}</span><span>${op.fact}</span>`;
        opsDiv.appendChild(el);
      }
    }

    document.getElementById("out-fold").textContent = out.fold || "-";
    const pretty = JSON.stringify(out, null, 2);
    document.getElementById("out-json").innerHTML = syntaxHighlight(pretty);
    document.getElementById("out-json-raw").value = pretty;
  } catch (err) {
    document.getElementById("out-fold").textContent = "Hata: " + err;
  } finally {
    btn.disabled = false;
    btn.textContent = t.run;
  }
}

loadExample("support");
setLang("tr");
</script>
</body>
</html>
"""
