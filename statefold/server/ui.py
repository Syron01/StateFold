"""StateFold Studio Web UI — Minimal Default Dark (#070708 / #FFFFFF / #2F71E3) with TR/EN switcher."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>StateFold</title>
<style>
  :root {
    --bg: #070708;
    --surface: #0D0E11;
    --pill: #14161B;
    --border: #1C1E24;
    --border-strong: #272A33;
    --fg: #FFFFFF;
    --muted: #8A8F98;
    --accent: #2F71E3;
    --code-bg: #090A0D;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; background: var(--bg); color: var(--fg);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif;
    font-size: 14px; line-height: 1.5;
  }
  .wrap { max-width: 920px; margin: 0 auto; padding: 24px 20px 56px; }
  .topbar {
    display: flex; align-items: center; justify-content: space-between;
    margin-bottom: 18px;
  }
  .brand { font-size: 16px; font-weight: 700; letter-spacing: -0.01em; display: flex; align-items: center; gap: 10px; }
  .dot { width: 8px; height: 8px; border-radius: 50%; background: #22c55e; display: inline-block; }
  .top-actions { display: flex; align-items: center; gap: 8px; }
  .pill-btn {
    background: var(--pill); color: var(--fg); border: 1px solid var(--border-strong);
    border-radius: 999px; padding: 6px 14px; font-size: 12.5px; font-weight: 600;
    cursor: pointer; display: inline-flex; align-items: center; gap: 6px; transition: .15s;
  }
  .pill-btn:hover { border-color: var(--accent); }
  .pill-btn.active { background: var(--accent); border-color: var(--accent); }

  .examples { display: flex; flex-wrap: wrap; gap: 7px; margin-bottom: 16px; }
  .ex-pill {
    background: var(--surface); color: var(--muted); border: 1px solid var(--border);
    border-radius: 999px; padding: 5px 12px; font-size: 12.5px; cursor: pointer; transition: .15s;
  }
  .ex-pill:hover { color: var(--fg); border-color: var(--border-strong); }

  .group-card {
    background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
    overflow: hidden; margin-bottom: 16px;
  }
  .group-row {
    padding: 13px 16px; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between; gap: 14px;
  }
  .group-row:last-child { border-bottom: none; }
  .group-col {
    padding: 13px 16px; border-bottom: 1px solid var(--border);
    display: flex; flex-direction: column; gap: 7px;
  }
  .group-col:last-child { border-bottom: none; }
  .lbl { font-size: 13px; color: var(--fg); font-weight: 500; min-width: 120px; }
  .sub-lbl { font-size: 12px; color: var(--muted); font-weight: 500; }

  select, input, textarea {
    background: var(--pill); color: var(--fg); border: 1px solid var(--border-strong);
    border-radius: 999px; padding: 7px 14px; font-size: 13px; font-family: inherit; outline: none;
  }
  select:focus, input:focus, textarea:focus { border-color: var(--accent); }
  textarea {
    width: 100%; border-radius: 10px; padding: 11px 13px; resize: vertical;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12.5px;
    background: var(--code-bg);
  }
  .input-full { width: 100%; }

  .run-row {
    display: flex; align-items: center; justify-content: space-between;
    padding: 12px 16px; background: var(--surface);
  }
  .meta { font-size: 12px; color: var(--muted); }
  .btn-accent {
    background: var(--accent); color: #fff; border: none; border-radius: 999px;
    padding: 8px 20px; font-size: 13px; font-weight: 600; cursor: pointer; transition: .15s;
  }
  .btn-accent:hover { filter: brightness(1.12); }
  .btn-accent:disabled { opacity: 0.5; cursor: wait; }

  .hidden { display: none; }
  .ops { display: flex; flex-wrap: wrap; gap: 6px; }
  .op {
    font-size: 12px; padding: 4px 10px; border-radius: 999px;
    background: var(--pill); border: 1px solid var(--border-strong);
  }
  .op-ADD { border-color: rgba(34,197,94,.45); color: #86efac; }
  .op-DROP { border-color: rgba(239,68,68,.45); color: #fca5a5; }
  .fold-text { font-size: 13.5px; color: var(--fg); white-space: pre-wrap; }

  .code-head {
    display: flex; align-items: center; justify-content: space-between;
    padding: 10px 16px; cursor: pointer; color: var(--muted); font-size: 12.5px; font-weight: 600;
    border-bottom: 1px solid var(--border); user-select: none;
  }
  .code-head:hover { color: var(--fg); }
  pre.code {
    margin: 0; padding: 14px 16px; background: var(--code-bg); overflow-x: auto;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 12.5px; line-height: 1.6;
  }
  .tok-key { color: #7dd3fc; }
  .tok-str { color: #a3e635; }
  .tok-num { color: #fbbf24; }
  .tok-bool { color: #c084fc; }
</style>
</head>
<body>
<div class="wrap">
  <div class="topbar">
    <div class="brand"><span class="dot"></span><span>StateFold</span></div>
    <div class="top-actions">
      <button class="pill-btn" id="btn-lang" onclick="toggleLang()">🌐 TR</button>
      <button class="pill-btn" id="btn-settings" onclick="toggleSettings()">⚙️ <span id="lbl-settings">Ayarlar</span></button>
    </div>
  </div>

  <!-- Ayarlar (Açılır/Kapanır, sade) -->
  <div class="group-card hidden" id="settings-card">
    <div class="group-row">
      <span class="lbl" id="lbl-domain">Kategori</span>
      <select id="in-domain">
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
        <option value="adversarial_long">adversarial_long</option>
      </select>
    </div>
    <div class="group-row">
      <span class="lbl" id="lbl-tools">Araçlar</span>
      <input id="in-tools" style="min-width:280px;" placeholder="refund_charge, update_email" />
    </div>
    <div class="group-col">
      <span class="sub-lbl" id="lbl-state">Mevcut Hafıza (her satır 1 bilgi)</span>
      <textarea id="in-state" rows="2"></textarea>
    </div>
  </div>

  <!-- Hazır Örnekler -->
  <div class="examples">
    <button class="ex-pill" onclick="loadExample('support')" id="ex-support">🎧 Müşteri Desteği</button>
    <button class="ex-pill" onclick="loadExample('code')" id="ex-code">💻 Kod Hatası</button>
    <button class="ex-pill" onclick="loadExample('security')" id="ex-security">🔒 Güvenlik Logu</button>
    <button class="ex-pill" onclick="loadExample('finance')" id="ex-finance">💰 Sözleşme</button>
    <button class="ex-pill" onclick="loadExample('roleplay')" id="ex-roleplay">🎭 RP Hafıza</button>
  </div>

  <!-- Ana Girdi Kartı -->
  <div class="group-card">
    <div class="group-col">
      <span class="sub-lbl" id="lbl-context">Bağlam</span>
      <textarea id="in-context" rows="6"></textarea>
    </div>
    <div class="group-row">
      <span class="lbl" id="lbl-query">Soru</span>
      <input id="in-query" class="input-full" />
    </div>
    <div class="run-row">
      <span class="meta" id="meta-line">205 MB Q5_K_M · :7870</span>
      <button class="btn-accent" id="btn-run" onclick="runFold()">Çalıştır</button>
    </div>
  </div>

  <!-- Sonuç Kartı -->
  <div class="group-card">
    <div class="group-row">
      <span class="lbl" id="lbl-route">Rota</span>
      <span id="out-route" class="sub-lbl">-</span>
    </div>
    <div class="group-col">
      <span class="sub-lbl" id="lbl-ops">Hafıza Güncellemesi</span>
      <div class="ops" id="out-ops"><span class="sub-lbl">-</span></div>
    </div>
    <div class="group-col">
      <span class="sub-lbl" id="lbl-fold">Özet (Fold)</span>
      <div class="fold-text" id="out-fold">-</div>
    </div>
    <div>
      <div class="code-head" onclick="toggleCode()">
        <span id="lbl-code">Kod Görünümü (JSON) ⌄</span>
        <span onclick="event.stopPropagation(); copyJson(this)" id="lbl-copy">Kopyala</span>
      </div>
      <pre class="code" id="out-json">{}</pre>
      <textarea id="out-json-raw" class="hidden"></textarea>
    </div>
  </div>
</div>

<script>
const T = {
  tr: {
    settings: "Ayarlar", domain: "Kategori", tools: "Araçlar", state: "Mevcut Hafıza (her satır 1 bilgi)",
    context: "Bağlam", query: "Soru", run: "Çalıştır", running: "İşleniyor...",
    route: "Rota", ops: "Hafıza Güncellemesi", fold: "Özet (Fold)",
    code: "Kod Görünümü (JSON) ⌄", copy: "Kopyala", copied: "Kopyalandı ✓",
    ex: { support: "🎧 Müşteri Desteği", code: "💻 Kod Hatası", security: "🔒 Güvenlik Logu", finance: "💰 Sözleşme", roleplay: "🎭 RP Hafıza" }
  },
  en: {
    settings: "Settings", domain: "Domain", tools: "Tools", state: "Current Memory (one per line)",
    context: "Context", query: "Query", run: "Run", running: "Running...",
    route: "Route", ops: "Memory Updates", fold: "Summary (Fold)",
    code: "Code Preview (JSON) ⌄", copy: "Copy", copied: "Copied ✓",
    ex: { support: "🎧 Support", code: "💻 Code Bug", security: "🔒 Security", finance: "💰 Finance", roleplay: "🎭 Roleplay" }
  }
};

const EXAMPLES = {
  support: {
    domain: "support", tools: "refund_charge, update_email, escalate",
    state: "eposta=ali@eskifirma.com\nfatura=beklemede",
    context: "[09:12] Müşteri: Geçen ay faturamda 2 kez 149$ kesilmiş (#INV-8821).\n[09:14] Müşteri: Hesap e-postam artık ali@eskifirma.com değil, ali@yenifirma.com.",
    query: "E-postayı güncelle ve çift ücret iadesini yönlendir."
  },
  code: {
    domain: "code", tools: "edit_file, run_tests, revert_commit",
    state: "service=payment_worker\ntimeout=30.0",
    context: "- old: timeout = 30.0\n+ new: timeout = 3.0\nTraceback: File \"payment_worker.py\", line 142 -> TimeoutError after 3000ms",
    query: "Hatayı özetle ve sonraki adımı seç."
  },
  security: {
    domain: "security", tools: "block_ip, revoke_token, ignore_noise",
    state: "ip_185.220.101.47=unknown",
    context: "INFO /readyz 200 OK (x120)\nWARN 47 failed SSH logins from 185.220.101.47 in 12s -> Accepted publickey for svc_deploy",
    query: "Gürültüyü ele, tehdidi değerlendir."
  },
  finance: {
    domain: "finance", tools: "approve_invoice, hold_wire, legal_review",
    state: "vade=Net-30\nlimit=100000",
    context: "Ek Protokol #2: Vade Net-30'dan Net-60'a, limit 100.000$'dan 250.000$'a çıkarıldı.",
    query: "Sözleşme değişikliğini işle."
  },
  roleplay: {
    domain: "roleplay", tools: "reply_in_character, save_memory",
    state: "kaelen_hp=85\nlyra_guven=supheli",
    context: "Kaelen paslı anahtarı bıraktı, Obsidyen Mühür'ü aldı. Tuzak sonrası HP 60'a düştü. Lyra artık müttefik.",
    query: "RP hafızasını güncelle."
  }
};

let lang = "tr";

function toggleLang() {
  lang = lang === "tr" ? "en" : "tr";
  const t = T[lang];
  document.getElementById("btn-lang").textContent = "🌐 " + lang.toUpperCase();
  document.getElementById("lbl-settings").textContent = t.settings;
  document.getElementById("lbl-domain").textContent = t.domain;
  document.getElementById("lbl-tools").textContent = t.tools;
  document.getElementById("lbl-state").textContent = t.state;
  document.getElementById("lbl-context").textContent = t.context;
  document.getElementById("lbl-query").textContent = t.query;
  document.getElementById("btn-run").textContent = t.run;
  document.getElementById("lbl-route").textContent = t.route;
  document.getElementById("lbl-ops").textContent = t.ops;
  document.getElementById("lbl-fold").textContent = t.fold;
  document.getElementById("lbl-code").textContent = t.code;
  document.getElementById("lbl-copy").textContent = t.copy;
  for (const k of Object.keys(t.ex)) {
    document.getElementById("ex-" + k).textContent = t.ex[k];
  }
}

function toggleSettings() {
  document.getElementById("settings-card").classList.toggle("hidden");
  document.getElementById("btn-settings").classList.toggle("active");
}

function toggleCode() {
  document.getElementById("out-json").classList.toggle("hidden");
}

function loadExample(k) {
  const ex = EXAMPLES[k];
  document.getElementById("in-domain").value = ex.domain;
  document.getElementById("in-tools").value = ex.tools;
  document.getElementById("in-state").value = ex.state;
  document.getElementById("in-context").value = ex.context;
  document.getElementById("in-query").value = ex.query;
}

function hl(jsonStr) {
  const esc = jsonStr.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  return esc.replace(/("(\\u[a-zA-Z0-9]{4}|\\[^u]|[^\\"])*"(\s*:)?|\b(true|false|null)\b|-?\d+(?:\.\d*)?(?:[eE][+\-]?\d+)?)/g, m => {
    let c = "tok-num";
    if (/^"/.test(m)) c = /:$/.test(m) ? "tok-key" : "tok-str";
    else if (/true|false|null/.test(m)) c = "tok-bool";
    return `<span class="${c}">${m}</span>`;
  });
}

function copyJson(el) {
  navigator.clipboard.writeText(document.getElementById("out-json-raw").value || "{}");
  el.textContent = T[lang].copied;
  setTimeout(() => el.textContent = T[lang].copy, 1400);
}

async function runFold() {
  const btn = document.getElementById("btn-run");
  btn.disabled = true; btn.textContent = T[lang].running;
  try {
    const res = await fetch("/v1/statefold", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        domain: document.getElementById("in-domain").value,
        tools: document.getElementById("in-tools").value.split(",").map(s=>s.trim()).filter(Boolean),
        current_state: document.getElementById("in-state").value.split("\n").map(s=>s.trim()).filter(Boolean),
        raw_context: document.getElementById("in-context").value,
        query: document.getElementById("in-query").value
      })
    });
    const data = await res.json();
    const out = data.output || data;
    const d = out.decision || {};
    document.getElementById("meta-line").textContent =
      `${data.raw_tokens} → ${data.fold_tokens} tok (${data.compression_ratio}x) · ${data.latency_ms} ms`;
    document.getElementById("out-route").textContent =
      `${d.route || "-"} · ${d.tool || "none"} (${Math.round((d.confidence||0)*100)}%)`;

    const ops = document.getElementById("out-ops");
    ops.innerHTML = "";
    if (!out.state || !out.state.length) {
      ops.innerHTML = `<span class="sub-lbl">-</span>`;
    } else {
      for (const op of out.state) {
        const s = document.createElement("span");
        s.className = `op op-${op.op}`;
        s.textContent = `${op.op}: ${op.fact}`;
        ops.appendChild(s);
      }
    }
    document.getElementById("out-fold").textContent = out.fold || "-";
    const pretty = JSON.stringify(out, null, 2);
    document.getElementById("out-json").innerHTML = hl(pretty);
    document.getElementById("out-json-raw").value = pretty;
  } finally {
    btn.disabled = false; btn.textContent = T[lang].run;
  }
}

loadExample("support");
</script>
</body>
</html>
"""
