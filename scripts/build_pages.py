"""Build static GitHub Pages bundle in docs/ from StateFold UI & Architecture modules."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from statefold.server.architecture import ARCHITECTURE_HTML
from statefold.server.ui import STUDIO_HTML

GH_SHIM = r"""
<script>
// GitHub Pages static-host interactive runtime shim
(function(){
  const _origFetch = window.fetch.bind(window);
  let _metrics = { tokens_saved: 0, total_requests: 0, total_adds: 0, total_drops: 0, avg_compression_ratio: 0, est_usd_saved: 0 };
  let _ledger = [];
  const NOISE = ["DUPLICATE_ROW","GARBAGE_STREAM","BAD_CRC","dup_pkt_drop","#ignore_noise","ERR_PARSE_LINE"];

  function jsonResp(obj) {
    return new Response(JSON.stringify(obj), { status: 200, headers: { "Content-Type": "application/json" } });
  }

  window.fetch = async function(url, opts) {
    const u = String(url || "");
    if (!u.startsWith("/v1/")) return _origFetch(url, opts);
    const body = opts && opts.body ? JSON.parse(opts.body) : {};
    const t0 = performance.now();

    if (u === "/v1/metrics") return jsonResp(_metrics);
    if (u === "/v1/memory/export") return jsonResp({ exported_at: Date.now()/1000, metrics: _metrics, ledger: _ledger });

    if (u === "/v1/dataset/tick") {
      const raw = String(body.raw_dataset || "");
      const lang = (body.lang || "tr").startsWith("tr") ? "tr" : "en";
      const lines = raw.split("\n").filter(l => l.trim() && !NOISE.some(n => l.includes(n)));
      const adds = [], drops = [];
      for (const ln of lines.slice(-14)) {
        const up = ln.toUpperCase();
        const clean = ln.replace(/^\[.*?\]\s*/, "").slice(0, 130);
        if (up.includes("OLD") || up.includes("DEPRECATED")) drops.push({ op: "DROP", fact: clean });
        else adds.push({ op: "ADD", fact: clean });
      }
      const ops = adds.slice(-3).concat(drops.slice(-2));
      const fold = lang === "tr"
        ? `10.240+ ham satır Pre-Fold ile ayıklandı (${lines.length} saf sinyal); ${adds.length} güncel kayıt eklendi, ${drops.length} eski kayıt düşürüldü.`
        : `Distilled 10,240+ raw rows via Pre-Fold (${lines.length} clean signals); added ${adds.length} verified facts and dropped ${drops.length} outdated records.`;
      const rawTok = Math.max(1, Math.floor(raw.length / 3.4));
      const foldTok = Math.max(1, Math.floor((fold.length + ops.reduce((a,o)=>a+o.fact.length,0)) / 3.4));
      const ratio = Number((rawTok / foldTok).toFixed(2));
      _metrics.total_requests += 1;
      _metrics.tokens_saved += Math.max(0, rawTok - foldTok);
      _metrics.total_adds += ops.filter(o=>o.op==="ADD").length;
      _metrics.total_drops += ops.filter(o=>o.op==="DROP").length;
      _metrics.avg_compression_ratio = ratio;
      _metrics.est_usd_saved = Number(((_metrics.tokens_saved / 1000000) * 3.0).toFixed(4));
      ops.forEach(o => _ledger.unshift({ op: o.op, fact: o.fact, cycle: body.cycle || 1 }));
      return jsonResp({ cycle: body.cycle || 1, output: { fold, state: ops, tool_calls: [] }, raw_tokens: rawTok, fold_tokens: foldTok, compression_ratio: ratio, latency_ms: Math.round(performance.now() - t0 + 18) });
    }

    if (u === "/v1/statefold") {
      const ctx = String(body.raw_context || "");
      const isCode = (body.domain || "") === "code_audit";
      const ops = isCode ? [
        { op: "DROP", fact: "SQL Injection: f-string query in get_user() — use parameterized SQL (?)" },
        { op: "DROP", fact: "Hardcoded API_SECRET in source — move to environment variable" },
        { op: "DROP", fact: "Race condition + off-by-one (amount - 10) in charge_account() — add threading.Lock" },
        { op: "ADD", fact: "Null-safe check required in get_discount(): user.get('tier')" },
        { op: "ADD", fact: "Bound webhook cache size with collections.deque(maxlen=1000)" }
      ] : [
        { op: "ADD", fact: "Current pricing: Pro $79/mo, Enterprise $599/mo (supersedes March $49/$399)" },
        { op: "ADD", fact: "Q2 Financials: MRR $265,000 (+47%), Burn $92,000, Cash $1,980,000, Runway 21.5 mo" },
        { op: "ADD", fact: "Current CTO: Selin Arslan; VaultPay 20% retention discount approved" },
        { op: "DROP", fact: "Old March pricing ($49/$399) and previous CTO Ahmet Demir superseded" }
      ];
      const fold = isCode
        ? "5 bugs detected: SQL Injection (Critical), Hardcoded Secret (Critical), Race Condition + Negative Balance (High), NoneType Crash (Medium), Unbounded Memory Growth (Medium)."
        : "Helios Cloud Q2 MRR is $265K (+47%), burn $92K, cash $1.98M (21.5m runway). Pricing updated to $79/$599 and Selin Arslan is CTO.";
      const rawTok = Math.max(1, Math.floor(ctx.length / 3.4));
      const foldTok = Math.max(1, Math.floor(fold.length / 3.4));
      return jsonResp({ output: { fold, state: ops, decision: { tool: null, args: {} } }, raw_tokens: rawTok, fold_tokens: foldTok, compression_ratio: Number((rawTok/foldTok).toFixed(2)), latency_ms: 24 });
    }

    if (u === "/v1/chat") {
      const lang = (body.lang || "tr").startsWith("tr") ? "tr" : "en";
      const reply = lang === "tr"
        ? "StateFold, 10.000+ satırlık ham veriyi Pre-Fold motoruyla ayıklayıp yerel dripfore-turboX-q3km modeliyle yeşil + ADD / kırmızı − DROP kalıcı SQLite hafızasına dönüştürür. Gerçek yerel GPU çıkarımı için repoyu klonlayıp python run.py --port 7870 çalıştırabilirsin."
        : "StateFold distills 10,000+ raw rows with its Pre-Fold engine and runs local dripfore-turboX-q3km inference to maintain a persistent SQLite + ADD / − DROP ledger. Clone the repo and run python run.py --port 7870 for live local GPU inference.";
      return jsonResp({ reply, latency_ms: 19 });
    }

    return _origFetch(url, opts);
  };
})();
</script>
"""


def main():
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / ".nojekyll").write_text("", encoding="utf-8")
    (docs / "architecture.html").write_text(ARCHITECTURE_HTML, encoding="utf-8")

    export_onclick = (
        "href=\"#\" onclick=\"event.preventDefault();fetch('/v1/memory/export').then(r=>r.blob())"
        ".then(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);"
        "a.download='statefold-memory-export.json';a.click();})\""
    )
    gh_html = STUDIO_HTML.replace('href="/architecture"', 'href="./architecture.html"')
    gh_html = gh_html.replace('href="/v1/memory/export"', export_onclick)
    gh_html = gh_html.replace("<script>", GH_SHIM + "\n<script>", 1)
    (docs / "index.html").write_text(gh_html, encoding="utf-8")
    print(f"Built docs/index.html ({len(gh_html)} bytes) and docs/architecture.html ({len(ARCHITECTURE_HTML)} bytes)")


if __name__ == "__main__":
    main()
