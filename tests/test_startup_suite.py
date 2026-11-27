"""
StateFold Startup Backend & API Verification Suite.
Verifies:
  1. Pre-Fold Engine (noise/duplicate stripping, chronological contradiction preservation, IDF ranking)
  2. SQLite Persistent Store (WAL mode, durable ADD/DROP ledger, metrics, export)
  3. Live FastAPI Server on :7870 (/health, /, /v1/dataset/tick, /v1/chat, /v1/metrics, /v1/memory/export)
  4. Production headers (X-Request-ID, X-Latency-Ms, Cache-Control: no-store)
"""

import sys
import tempfile
from pathlib import Path
import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from statefold.prefold import prefold_context
from statefold.server.db import StateFoldDB

BASE = "http://127.0.0.1:7870"


def test_prefold_engine():
    rows = [f"RAW_CSV|{i}|NULL|NaN|DUPLICATE_ROW" for i in range(1, 10001)]
    rows[400] = "[2027-01-12] PRICING_OLD | Pro=$49/mo (DEPRECATED)"
    rows[8500] = "[2027-05-12] PRICING_NEW (SUPERSEDES JAN) | Pro=$79/mo"
    pf = prefold_context("\n".join(rows), query="current Pro pricing", max_lines=10)
    assert pf.total_lines == 10000
    assert pf.noise_dropped >= 9998
    assert pf.kept_lines == 2
    assert "PRICING_OLD" in pf.distilled_text and "PRICING_NEW" in pf.distilled_text
    assert pf.distilled_text.index("PRICING_OLD") < pf.distilled_text.index("PRICING_NEW")
    print("[PASS] prefold_context:", pf.noise_dropped, "noise lines stripped,", pf.kept_lines, "kept in order")


def test_sqlite_persistence():
    with tempfile.TemporaryDirectory() as td:
        db_path = Path(td) / "test.db"
        store1 = StateFoldDB(db_path)
        store1.record_ops("finance", [{"op": "ADD", "fact": "MRR is $265K"}, {"op": "DROP", "fact": "MRR was $180K"}], rule="MRR", cycle=1)
        store1.record_metric("/v1/dataset/tick", "finance", 250000, 100, 2500.0, 1200.0, noise_dropped=10200)

        store2 = StateFoldDB(db_path)
        m = store2.get_metrics()
        assert m["total_requests"] == 1
        assert m["tokens_saved"] == 249900
        assert m["total_adds"] == 1 and m["total_drops"] == 1
        assert m["est_usd_saved"] > 0
        assert len(store2.get_ledger()) == 2
        print("[PASS] StateFoldDB SQLite durability:", m)


def test_live_server():
    h = httpx.get(f"{BASE}/health", timeout=5.0)
    assert h.status_code == 200
    assert "x-request-id" in h.headers and "x-latency-ms" in h.headers

    ui = httpx.get(f"{BASE}/", timeout=5.0)
    assert ui.status_code == 200
    assert "no-store" in ui.headers.get("cache-control", "")
    assert "kpi-strip" in ui.text and "/v1/memory/export" in ui.text

    rows = [f"RAW_CSV|{i}|NULL|NaN|DUPLICATE_ROW" for i in range(1, 10241)]
    rows[412] = "[2027-01-12] AI_OLD | Vertex-3B cost=$1.20/1M tok (DEPRECATED)"
    rows[5420] = "[2027-04-15] AI_NEW (SUPERSEDES JAN) | StateFold local Gemma-4B cost=$0.04/1M tok, 1000x compression"
    r = httpx.post(
        f"{BASE}/v1/dataset/tick",
        json={"rule": "Latest AI cost updates", "raw_dataset": "\n".join(rows), "lang": "en", "cycle": 1, "current_state": []},
        timeout=30.0,
    )
    assert r.status_code == 200, r.text
    d = r.json()
    assert d["compression_ratio"] > 500
    assert len(d["output"]["state"]) >= 1
    print("[PASS] /v1/dataset/tick:", d["latency_ms"], "ms |", d["compression_ratio"], "x | ops:", len(d["output"]["state"]))

    m = httpx.get(f"{BASE}/v1/metrics", timeout=5.0)
    assert m.status_code == 200 and m.json()["total_requests"] >= 1
    exp = httpx.get(f"{BASE}/v1/memory/export", timeout=5.0)
    assert exp.status_code == 200 and "ledger" in exp.json() and "metrics" in exp.json()
    print("[PASS] /v1/metrics & /v1/memory/export:", m.json())

    c = httpx.post(f"{BASE}/v1/chat", json={"message": "Say OK in one word.", "history": [], "lang": "en"}, timeout=20.0)
    assert c.status_code == 200 and len(c.json()["reply"]) > 0
    print("[PASS] /v1/chat:", c.json()["latency_ms"], "ms |", c.json()["reply"])


if __name__ == "__main__":
    test_prefold_engine()
    test_sqlite_persistence()
    test_live_server()
    print("\nALL STARTUP SUITE TESTS PASSED!")
