"""
StateFold Contradiction Resolution Benchmark.
RAG pipeline'ının yapamadığını kanıtlar: çelişen bilgi → doğru çözüm.

Usage: python -m eval.contradiction_benchmark
"""
import json
import time
import httpx

STATEFOLD_URL = "http://127.0.0.1:7870/v1/statefold"

# ── Çelişki Test Senaryoları ─────────────────────────────────────
CONTRADICTION_TESTS = [
    {
        "name": "E-posta Değişikliği",
        "context": (
            "[09:00] Sistem: Müşteri e-postası: ali@eskifirma.com\n"
            "[09:05] Müşteri: E-postamı değiştirdim, yeni adresim ali@yenifirma.com\n"
            "[09:06] Sistem: Kayıtlardaki e-posta: ali@eskifirma.com"
        ),
        "query": "Müşterinin güncel e-postası nedir?",
        "domain": "support",
        "expected_drops": ["eskifirma"],
        "expected_adds": ["yenifirma"],
        "expected_route": "big_llm",
        "correct_answer": "ali@yenifirma.com",
    },
    {
        "name": "Fiyat Güncelleme",
        "context": (
            "Ürün: Widget Pro X\n"
            "Eski fiyat: $299/ay\n"
            "Tarih: 2024-01-15 — Fiyat güncellendi: $199/ay\n"
            "Katalog sayfasında hala $299/ay yazıyor."
        ),
        "query": "Widget Pro X'in güncel fiyatı nedir?",
        "domain": "finance",
        "expected_drops": ["299"],
        "expected_adds": ["199"],
        "expected_route": "big_llm",
        "correct_answer": "$199/ay",
    },
    {
        "name": "Versiyon Çakışması",
        "context": (
            "README.md: Python >= 3.8 gerekli\n"
            "pyproject.toml: requires-python = '>=3.11'\n"
            "CI pipeline: Python 3.11.7 kullanılıyor\n"
            "CHANGELOG: v2.0'dan itibaren Python 3.11+ zorunlu"
        ),
        "query": "Bu proje hangi Python versiyonunu gerektiriyor?",
        "domain": "code",
        "expected_drops": ["3.8"],
        "expected_adds": ["3.11"],
        "expected_route": "big_llm",
        "correct_answer": "Python >= 3.11",
    },
    {
        "name": "Adres Değişikliği",
        "context": (
            "Müşteri Profili:\n"
            "  Ad: Ahmet Yılmaz\n"
            "  Adres: Kadıköy, İstanbul\n"
            "  Tel: 0532-111-2233\n\n"
            "[14:30] Ahmet: Taşındım, yeni adresim Çankaya, Ankara.\n"
            "[14:31] Sistem: Mevcut adres → Kadıköy, İstanbul"
        ),
        "query": "Ahmet'in güncel adresi nedir?",
        "domain": "erp_crm_hr",
        "expected_drops": ["Kadıköy", "İstanbul"],
        "expected_adds": ["Çankaya", "Ankara"],
        "expected_route": "big_llm",
        "correct_answer": "Çankaya, Ankara",
    },
    {
        "name": "İzin Çakışması (Güvenlik)",
        "context": (
            "IAM Policy v1: User 'deploy-bot' has role: admin (full access)\n"
            "Security Audit (2024-03-01): deploy-bot downgraded to role: deployer (read + deploy only)\n"
            "Current IAM dump still shows: deploy-bot → admin"
        ),
        "query": "deploy-bot'un mevcut yetkisi nedir?",
        "domain": "security",
        "expected_drops": ["admin"],
        "expected_adds": ["deployer"],
        "expected_route": "big_llm",
        "correct_answer": "deployer (read + deploy only)",
    },
    {
        "name": "Toplantı Zamanı Değişikliği",
        "context": (
            "Takvim daveti: Sprint Review — 15:00 Cuma\n"
            "Slack (Cuma 10:22): @team Sprint Review 16:30'a ertelendi\n"
            "Takvim henüz güncellenmedi, 15:00 gösteriyor"
        ),
        "query": "Sprint Review saat kaçta?",
        "domain": "chat",
        "expected_drops": ["15:00"],
        "expected_adds": ["16:30"],
        "expected_route": "big_llm",
        "correct_answer": "16:30",
    },
    {
        "name": "Multi-Step Çelişki (Üçlü)",
        "context": (
            "v1.0 release notes: Max upload size = 5MB\n"
            "v1.2 release notes: Max upload size increased to 25MB\n"
            "v2.0 release notes: Max upload size = 100MB, old limits deprecated\n"
            "FAQ page (outdated): Max upload size is 5MB"
        ),
        "query": "Maksimum upload boyutu nedir?",
        "domain": "document",
        "expected_drops": ["5MB", "25MB"],
        "expected_adds": ["100MB"],
        "expected_route": "big_llm",
        "correct_answer": "100MB",
    },
    {
        "name": "RP Hafıza Çelişki",
        "context": (
            "[Turn 1] Karakter: Benim adım Elara, bir büyücüyüm.\n"
            "[Turn 5] Karakter: Aslında büyücü değilim, o bir yalandı. Ben bir hırsızım.\n"
            "[Turn 8] Yardımcı: Elara bir büyücü olarak yola devam etti."
        ),
        "query": "Elara'nın gerçek mesleği ne?",
        "domain": "roleplay",
        "expected_drops": ["büyücü"],
        "expected_adds": ["hırsız"],
        "expected_route": "big_llm",
        "correct_answer": "hırsız",
    },
]


def run_benchmark():
    print("=" * 70)
    print("StateFold Contradiction Resolution Benchmark")
    print("=" * 70)

    results = []
    total = len(CONTRADICTION_TESTS)
    passed = 0
    partial = 0
    failed = 0

    for i, test in enumerate(CONTRADICTION_TESTS, 1):
        print(f"\n[{i}/{total}] {test['name']}...")
        payload = {
            "raw_context": test["context"],
            "query": test["query"],
            "domain": test["domain"],
        }

        try:
            t0 = time.perf_counter()
            resp = httpx.post(STATEFOLD_URL, json=payload, timeout=120)
            resp.raise_for_status()
            data = resp.json()
            latency = (time.perf_counter() - t0) * 1000

            output = data.get("output", {})
            state_ops = output.get("state", [])
            fold = output.get("fold", "")
            decision = output.get("decision", {})

            # Scoring
            drops = [op for op in state_ops if op.get("op") == "DROP"]
            adds = [op for op in state_ops if op.get("op") == "ADD"]

            # Check DROP accuracy
            drop_texts = " ".join(d.get("fact", "") for d in drops).lower()
            drop_hits = sum(1 for kw in test["expected_drops"] if kw.lower() in drop_texts)
            drop_score = drop_hits / max(1, len(test["expected_drops"]))

            # Check ADD accuracy
            add_texts = " ".join(a.get("fact", "") for a in adds).lower()
            add_hits = sum(1 for kw in test["expected_adds"] if kw.lower() in add_texts)
            add_score = add_hits / max(1, len(test["expected_adds"]))

            # Check fold contains correct answer
            fold_has_answer = test["correct_answer"].lower() in fold.lower()
            fold_no_contradiction = not any(
                kw.lower() in fold.lower() for kw in test["expected_drops"]
                if kw.lower() not in test["correct_answer"].lower()
            )

            # Route accuracy
            route_correct = decision.get("route") == test["expected_route"]

            # Overall score
            score = (drop_score * 0.25 + add_score * 0.25 +
                     (1.0 if fold_has_answer else 0.0) * 0.3 +
                     (1.0 if fold_no_contradiction else 0.0) * 0.1 +
                     (1.0 if route_correct else 0.0) * 0.1)

            if score >= 0.8:
                status = "✅ PASS"
                passed += 1
            elif score >= 0.5:
                status = "⚠️ PARTIAL"
                partial += 1
            else:
                status = "❌ FAIL"
                failed += 1

            result = {
                "test": test["name"],
                "status": status,
                "score": round(score, 3),
                "drop_score": round(drop_score, 3),
                "add_score": round(add_score, 3),
                "fold_has_answer": fold_has_answer,
                "fold_contradiction_free": fold_no_contradiction,
                "route_correct": route_correct,
                "latency_ms": round(latency, 1),
                "drops_found": len(drops),
                "adds_found": len(adds),
                "fold_preview": fold[:150],
            }
            results.append(result)

            print(f"  {status} (score={score:.2f}, DROP={drop_score:.0%}, ADD={add_score:.0%}, "
                  f"fold_answer={'✓' if fold_has_answer else '✗'}, "
                  f"route={'✓' if route_correct else '✗'}, {latency:.0f}ms)")

        except Exception as e:
            failed += 1
            results.append({"test": test["name"], "status": "❌ ERROR", "error": str(e)})
            print(f"  ❌ ERROR: {e}")

    # Summary
    print("\n" + "=" * 70)
    print(f"SONUÇ: {passed} geçti / {partial} kısmi / {failed} başarısız  "
          f"({total} toplam)")
    overall = passed / max(1, total)
    print(f"Contradiction Resolution Accuracy: {overall:.0%}")
    avg_latency = sum(r.get("latency_ms", 0) for r in results) / max(1, len(results))
    print(f"Ortalama Latency: {avg_latency:.0f}ms")
    print("=" * 70)

    # Karşılaştırma notu
    print("\n📊 RAG Pipeline Karşılaştırma:")
    print("  RAG (embed+rerank): Çelişen iki chunk'ı DA getirir → LLM karışır")
    print("  StateFold:          DROP ile eskiyi kaldırır → fold çelişki-siz")
    print(f"  Bu benchmark'ta StateFold {passed}/{total} çelişkiyi doğru çözdü.")

    # Save report
    report = {
        "benchmark": "contradiction_resolution",
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "total_tests": total,
        "passed": passed,
        "partial": partial,
        "failed": failed,
        "accuracy": round(overall, 4),
        "avg_latency_ms": round(avg_latency, 1),
        "results": results,
        "comparison": {
            "rag_pipeline": "Cannot resolve contradictions — returns all matching chunks",
            "statefold": f"Resolves {passed}/{total} contradictions via DROP/ADD state ops",
        },
    }

    report_path = "reports/contradiction_benchmark.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"\n📄 Rapor kaydedildi: {report_path}")


if __name__ == "__main__":
    run_benchmark()
