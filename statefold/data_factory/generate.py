"""
StateFold Sentetik Veri Fabrikası.
Dripfore-TurboX öğretmenini llama.cpp üzerinden çağırarak
(raw_context + query) → StateFoldOutput JSON eğitim verisi üretir.
"""
import argparse
import http.client
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    DOMAINS,
    LLAMA_SERVER,
    RUNTIME_MODELS,
    SAMPLES_PER_DOMAIN,
    STATEFOLD_SYSTEM_PROMPT,
    TEACHER_HOST,
    TEACHER_PORT,
)
from statefold.schema import StateFoldOutput, extract_json_from_text, estimate_tokens

PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"


# ── Öğretmen Bağlantısı ─────────────────────────────────────────

def call_teacher(
    system: str,
    user: str,
    max_tokens: int = 1024,
    temperature: float = 0.4,
    retries: int = 2,
) -> str | None:
    """llama.cpp /v1/chat/completions endpoint'ine istek at, ham text döndür."""
    payload = json.dumps({
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "max_tokens": max_tokens,
        "temperature": temperature,
        "top_p": 0.9,
        "min_p": 0.05,
        "repeat_penalty": 1.03,
        "cache_prompt": True,
        "stream": False,
    }).encode("utf-8")

    for attempt in range(retries + 1):
        try:
            conn = http.client.HTTPConnection(TEACHER_HOST, TEACHER_PORT, timeout=120)
            conn.request(
                "POST", "/v1/chat/completions",
                body=payload,
                headers={"Content-Type": "application/json"},
            )
            resp = conn.getresponse()
            body = json.loads(resp.read().decode("utf-8"))
            conn.close()
            text = body["choices"][0]["message"].get("content", "")
            if text.strip():
                return text.strip()
        except Exception as e:
            if attempt < retries:
                time.sleep(2)
            else:
                print(f"  [HATA] Öğretmen çağrısı başarısız: {e}", flush=True)
    return None


def wait_teacher_ready(timeout_sec: float = 30.0) -> bool:
    """llama.cpp /health endpoint'ini bekle."""
    deadline = time.perf_counter() + timeout_sec
    while time.perf_counter() < deadline:
        try:
            c = http.client.HTTPConnection(TEACHER_HOST, TEACHER_PORT, timeout=2)
            c.request("GET", "/health")
            r = c.getresponse()
            body = r.read()
            c.close()
            if r.status == 200 and b"ok" in body:
                return True
        except Exception:
            pass
        time.sleep(0.3)
    return False


# ── Sentetik Ham Bağlam Üretimi ──────────────────────────────────

def generate_raw_context(domain: str, idx: int) -> tuple[str, str, list[str], list[str]]:
    """
    Her domain için sentetik (raw_context, query, current_state, tools) üret.
    Basit template + randomizasyon — öğretmen bunları gerçekçi JSON'a dönüştürecek.
    """
    rng = random.Random(42 + idx)

    if domain == "code":
        return _gen_code_context(rng, idx)
    elif domain == "support":
        return _gen_support_context(rng, idx)
    elif domain == "security":
        return _gen_security_context(rng, idx)
    elif domain == "finance":
        return _gen_finance_context(rng, idx)
    elif domain == "document":
        return _gen_document_context(rng, idx)
    else:
        return _gen_document_context(rng, idx)


def _gen_code_context(rng: random.Random, idx: int) -> tuple[str, str, list[str], list[str]]:
    files = ["auth.py", "middleware.py", "api/routes.py", "models/user.py", "config.py",
             "utils/cache.py", "services/payment.py", "db/migrations.py", "tests/test_auth.py"]
    error_types = [
        ("AssertionError", "test_login_expiry", "assert response.status_code == 200, got 401"),
        ("TypeError", "process_payment", "'NoneType' object is not subscriptable"),
        ("KeyError", "get_user_profile", "KeyError: 'email'"),
        ("ValueError", "validate_token", "invalid literal for int() with base 10"),
        ("ConnectionError", "fetch_remote_config", "Connection refused on port 5432"),
        ("ImportError", "test_integration", "No module named 'services.legacy'"),
        ("IndexError", "parse_csv_row", "list index out of range"),
        ("AttributeError", "serialize_response", "'dict' object has no attribute 'to_json'"),
    ]
    err = rng.choice(error_types)
    file_a = rng.choice(files[:5])
    file_b = rng.choice(files[5:])
    line_a = rng.randint(10, 150)
    line_b = rng.randint(20, 200)
    old_val = rng.choice(["secret_key_v1", "3600", "True", "'utf-8'", "localhost"])
    new_val = rng.choice(["secret_key_v2", "7200", "False", "'utf-16'", "0.0.0.0"])

    raw = (
        f"=== REPO YAPISI ===\n"
        f"src/{file_a}\n"
        f"src/{file_b}\n"
        f"tests/test_auth.py\n"
        f"config.py\n\n"
        f"=== GIT DIFF (son commit) ===\n"
        f"--- a/src/{file_a}\n+++ b/src/{file_a}\n"
        f"@@ -{line_a},3 +{line_a},3 @@\n"
        f"-    TOKEN_EXPIRY = {old_val}\n"
        f"+    TOKEN_EXPIRY = {new_val}\n\n"
        f"=== PYTEST ÇIKTISI ===\n"
        f"FAILED tests/test_auth.py::{err[1]} - {err[0]}: {err[2]}\n"
        f"  File \"src/{file_a}\", line {line_a}, in {err[1]}\n"
        f"  File \"src/{file_b}\", line {line_b}, in helper_func\n"
        f"    result = data['token'] if data else None\n\n"
        f"=== {file_a} (ilgili kısım) ===\n"
        f"class AuthManager:\n"
        f"    TOKEN_EXPIRY = {new_val}  # değişti\n"
        f"    def validate(self, token):\n"
        f"        if token.exp < time.time():  # satır {line_a}\n"
        f"            raise {err[0]}('{err[2]}')\n\n"
        f"=== {file_b} (ilgili kısım) ===\n"
        f"def helper_func(data):\n"
        f"    return data['token']  # satır {line_b}, NoneType hatası burada\n"
    )
    query = f"Bu test neden başarısız oluyor? {err[1]} hatası nasıl düzeltilir?"
    tools = ["edit_file", "run_test", "search_code", "read_file"]
    state = [f"{file_a}:TOKEN_EXPIRY eski değer {old_val}"]
    return raw, query, state, tools


def _gen_support_context(rng: random.Random, idx: int) -> tuple[str, str, list[str], list[str]]:
    order_id = rng.randint(1000, 9999)
    cities = ["İstanbul", "Ankara", "İzmir", "Bursa", "Antalya", "Konya", "Adana"]
    old_city = rng.choice(cities)
    new_city = rng.choice([c for c in cities if c != old_city])
    products = ["Bluetooth Kulaklık", "Mekanik Klavye", "USB-C Hub", "Monitör Standı", "Webcam"]
    product = rng.choice(products)
    price = rng.randint(150, 2500)
    statuses = ["Hazırlanıyor", "Kargoya Verildi", "Dağıtımda", "Teslim Edildi"]
    status = rng.choice(statuses[:2])  # henüz teslim edilmemiş
    request_types = [
        (f"Siparişimin adresini {new_city}'e değiştirmek istiyorum", "address_change"),
        (f"Bu ürünü iade etmek istiyorum, beklediğim gibi değil", "return"),
        (f"Kargom nerede, 5 gündür bekliyorum", "tracking"),
        (f"Yanlış ürün geldi, {product} yerine başka bir şey geldi", "wrong_item"),
    ]
    req, req_type = rng.choice(request_types)

    raw = (
        f"=== SİPARİŞ BİLGİSİ ===\n"
        f"Sipariş No: #{order_id}\n"
        f"Ürün: {product}\n"
        f"Fiyat: {price} TL\n"
        f"Teslimat Adresi: {old_city}\n"
        f"Durum: {status}\n"
        f"Sipariş Tarihi: 2024-03-{rng.randint(1,28):02d}\n\n"
        f"=== MÜŞTERİ SOHBET GEÇMİŞİ ===\n"
        f"[Müşteri]: Merhaba, #{order_id} numaralı siparişim hakkında bilgi almak istiyorum.\n"
        f"[Destek]: Merhaba, siparişiniz şu an '{status}' durumunda. Size nasıl yardımcı olabilirim?\n"
        f"[Müşteri]: {req}\n"
        f"[Müşteri]: Acil olursa sevinirim, haftaya bir etkinlik var.\n"
    )
    query = f"Müşterinin #{order_id} siparişi hakkındaki talebi nedir ve ne yapılmalı?"
    tools = ["update_shipping_address", "cancel_order", "initiate_refund", "escalate_to_human", "check_inventory"]
    state = [f"Sipariş #{order_id} teslimat adresi: {old_city}"]
    return raw, query, state, tools


def _gen_security_context(rng: random.Random, idx: int) -> tuple[str, str, list[str], list[str]]:
    ip = f"{rng.randint(1,223)}.{rng.randint(0,255)}.{rng.randint(0,255)}.{rng.randint(1,254)}"
    attempts = rng.randint(50, 800)
    interval = rng.choice([1, 2, 3, 5])
    endpoints = ["/login", "/api/auth", "/admin/login", "/wp-login.php", "/api/v1/token"]
    endpoint = rng.choice(endpoints)
    methods = ["POST", "GET"]
    method = rng.choice(methods)
    attack_types = [
        ("credential_stuffing", f"{attempts} {method} {endpoint} isteği {interval} saniyede"),
        ("port_scan", f"1-1024 arası port taraması {interval} saniyede"),
        ("sql_injection", f"SQL injection denemeleri: ' OR 1=1 --, UNION SELECT"),
        ("brute_force", f"{attempts} başarısız giriş denemesi {interval} dakikada"),
    ]
    attack = rng.choice(attack_types)
    user_agents = [
        "Mozilla/5.0 (compatible; Googlebot/2.1)",
        "python-requests/2.28.1",
        "curl/7.88.1",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    ]
    ua = rng.choice(user_agents)

    raw = (
        f"=== SUNUCU ERİŞİM LOGLARI (son 60 saniye) ===\n"
        f"[2024-03-15 14:32:01] {ip} {method} {endpoint} 401 - UA: {ua}\n"
        f"[2024-03-15 14:32:01] {ip} {method} {endpoint} 401 - UA: {ua}\n"
        f"[2024-03-15 14:32:02] {ip} {method} {endpoint} 401 - UA: {ua}\n"
        f"... ({attempts} satır toplam)\n"
        f"[2024-03-15 14:32:{interval:02d}] {ip} {method} {endpoint} 401 - UA: {ua}\n\n"
        f"=== FIREWALL DURUMU ===\n"
        f"IP {ip}: Şu an engellenmemiş\n"
        f"Son 24 saat engellenen IP sayısı: {rng.randint(5, 50)}\n\n"
        f"=== IDS/IPS ALARMLARI ===\n"
        f"ALARM: {attack[0].upper()} tespit edildi\n"
        f"Kaynak: {ip}\n"
        f"Detay: {attack[1]}\n"
        f"Şiddet: {'YÜKSEK' if attempts > 200 else 'ORTA'}\n"
    )
    query = f"{ip} adresinden gelen trafik tehlikeli mi? Ne yapılmalı?"
    tools = ["firewall_block_ip", "quarantine_host", "rotate_credentials", "create_incident", "send_alert"]
    state = []
    return raw, query, state, tools


def _gen_finance_context(rng: random.Random, idx: int) -> tuple[str, str, list[str], list[str]]:
    contract_id = f"SZ-{rng.randint(2020,2024)}-{rng.randint(100,999)}"
    old_amount = rng.randint(10000, 500000)
    new_amount = int(old_amount * rng.uniform(1.05, 1.35))
    currency = rng.choice(["TL", "USD", "EUR"])
    parties = [("ABC Teknoloji A.Ş.", "XYZ Yazılım Ltd."), ("Mega Holding", "Delta Lojistik"),
               ("Fintek Capital", "Alya Danışmanlık"), ("Global Ticaret", "Nova Üretim")]
    party_a, party_b = rng.choice(parties)
    old_date = f"2024-0{rng.randint(1,6)}-{rng.randint(1,28):02d}"
    new_date = f"2024-{rng.randint(7,12):02d}-{rng.randint(1,28):02d}"
    clause_num = rng.randint(3, 15)

    raw = (
        f"=== SÖZLEŞME: {contract_id} ===\n"
        f"Taraflar: {party_a} (Alıcı) — {party_b} (Satıcı)\n"
        f"İmza Tarihi: {old_date}\n\n"
        f"=== ORİJİNAL MADDE {clause_num} ===\n"
        f"Toplam bedel: {old_amount:,} {currency}\n"
        f"Ödeme vadesi: İmza tarihinden itibaren 30 gün\n"
        f"Gecikme faizi: Yıllık %12\n\n"
        f"=== DEĞİŞİKLİK EKİ (Tarih: {new_date}) ===\n"
        f"Madde {clause_num} aşağıdaki şekilde değiştirilmiştir:\n"
        f"Toplam bedel: {new_amount:,} {currency} (eski: {old_amount:,} {currency})\n"
        f"Ödeme vadesi: İmza tarihinden itibaren 45 gün (eski: 30 gün)\n"
        f"Gecikme faizi: Yıllık %15 (eski: %12)\n\n"
        f"=== FATURA ===\n"
        f"Fatura No: FTR-{rng.randint(1000,9999)}\n"
        f"Tutar: {new_amount:,} {currency}\n"
        f"Son Ödeme: {new_date}\n"
    )
    query = f"{contract_id} sözleşmesinin güncel bedeli ve ödeme koşulları nedir?"
    tools = ["update_invoice", "flag_discrepancy", "calculate_total", "notify_legal_team"]
    state = [f"{contract_id} eski bedel: {old_amount:,} {currency}"]
    return raw, query, state, tools


def _gen_document_context(rng: random.Random, idx: int) -> tuple[str, str, list[str], list[str]]:
    doc_types = [
        ("Ürün Fiyat Listesi", "fiyat"),
        ("Şirket Adres Bilgileri", "adres"),
        ("Personel İletişim Rehberi", "telefon"),
        ("Teknik Şartname v2.1", "spesifikasyon"),
        ("Politika Dokümanı", "kural"),
    ]
    doc_type, field = rng.choice(doc_types)

    if field == "fiyat":
        items = ["Paket A", "Paket B", "Paket C", "Enterprise", "Starter"]
        item = rng.choice(items)
        old_val = f"{rng.randint(50, 500)} TL/ay"
        new_val = f"{rng.randint(60, 600)} TL/ay"
    elif field == "adres":
        old_val = f"Levent Mah. No:{rng.randint(1,50)}, İstanbul"
        new_val = f"Çankaya Cad. No:{rng.randint(1,80)}, Ankara"
    elif field == "telefon":
        old_val = f"+90 212 {rng.randint(100,999)} {rng.randint(10,99)} {rng.randint(10,99)}"
        new_val = f"+90 312 {rng.randint(100,999)} {rng.randint(10,99)} {rng.randint(10,99)}"
    elif field == "spesifikasyon":
        old_val = f"Maks. {rng.randint(100,500)} kullanıcı, {rng.randint(10,50)} GB depolama"
        new_val = f"Maks. {rng.randint(500,2000)} kullanıcı, {rng.randint(50,200)} GB depolama"
    else:
        old_val = "Uzaktan çalışma: Haftada 2 gün"
        new_val = f"Uzaktan çalışma: Haftada {rng.randint(3,5)} gün"

    raw = (
        f"=== DOKÜMAN: {doc_type} ===\n"
        f"Son güncelleme: 2024-01-15\n\n"
        f"[Eski versiyon]\n"
        f"{item if field == 'fiyat' else doc_type}: {old_val}\n\n"
        f"=== GÜNCELLEME (2024-03-20) ===\n"
        f"[Yeni versiyon]\n"
        f"{item if field == 'fiyat' else doc_type}: {new_val}\n"
        f"Değişiklik sebebi: Yıllık revizyon\n"
    )
    query = f"Güncel {field} bilgisi nedir?"
    tools = ["update_field", "lookup_value", "notify_stakeholder", "generate_diff"]
    state = [f"{doc_type} eski {field}: {old_val}"]
    return raw, query, state, tools


# ── Ana Üretim Döngüsü ──────────────────────────────────────────

def generate_one_sample(
    domain: str,
    idx: int,
    domain_prompt: str,
    max_retries: int = 3,
) -> dict | None:
    """Tek bir eğitim örneği üret. Başarısızsa None döndür."""
    raw_context, query, current_state, tools = generate_raw_context(domain, idx)

    user_msg = (
        f"DOMAIN: {domain}\n"
        f"AVAILABLE TOOLS: {', '.join(tools)}\n"
        f"CURRENT STATE: {json.dumps(current_state, ensure_ascii=False)}\n\n"
        f"=== RAW CONTEXT START ===\n{raw_context}\n=== RAW CONTEXT END ===\n\n"
        f"QUERY: {query}\n\n"
        f"Now produce the StateFold JSON output:"
    )

    system = STATEFOLD_SYSTEM_PROMPT + "\n\n" + domain_prompt

    for attempt in range(max_retries):
        raw_output = call_teacher(system, user_msg, max_tokens=1024, temperature=0.35 + attempt * 0.1)
        if not raw_output:
            continue

        try:
            json_str = extract_json_from_text(raw_output)
            output = StateFoldOutput.model_validate(json.loads(json_str))

            # Temel kalite kontrolleri
            if estimate_tokens(output.fold) > 2000:
                continue
            if not output.state and output.decision.route != "abort":
                continue

            sample = {
                "domain": domain,
                "input": {
                    "raw_context": raw_context,
                    "query": query,
                    "current_state": current_state,
                    "tools": tools,
                },
                "output": output.model_dump(),
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user_msg},
                    {"role": "assistant", "content": json_str},
                ],
            }
            return sample

        except (json.JSONDecodeError, ValueError) as e:
            if attempt < max_retries - 1:
                print(f"  [retry {attempt+1}] {domain}#{idx}: {str(e)[:80]}", flush=True)
            continue

    return None


def main():
    parser = argparse.ArgumentParser(description="StateFold sentetik veri üretici")
    parser.add_argument("--domains", default="all", help="Üretilecek domain'ler (virgülle ayrılmış veya 'all')")
    parser.add_argument("--samples-per-domain", type=int, default=SAMPLES_PER_DOMAIN)
    parser.add_argument("--output", default=str(Path(__file__).resolve().parent.parent.parent / "data" / "statefold_raw.jsonl"))
    parser.add_argument("--append", action="store_true", help="Mevcut dosyaya ekle")
    args = parser.parse_args()

    domains = DOMAINS if args.domains == "all" else [d.strip() for d in args.domains.split(",")]

    # Öğretmen hazır mı kontrol et
    if not wait_teacher_ready(10):
        print("[HATA] Öğretmen model (llama.cpp) çalışmıyor!", flush=True)
        print(f"  Önce başlat: python chat_app/server.py", flush=True)
        sys.exit(1)
    print("[OK] Öğretmen modele bağlandı", flush=True)

    # Domain promptlarını yükle
    domain_prompts = {}
    prompt_map = {
        "code": "code_repo.txt",
        "support": "customer_support.txt",
        "security": "security_logs.txt",
        "finance": "finance_legal.txt",
        "document": "doc_revision.txt",
    }
    for d in domains:
        pfile = PROMPTS_DIR / prompt_map.get(d, "doc_revision.txt")
        domain_prompts[d] = pfile.read_text(encoding="utf-8").strip() if pfile.exists() else ""

    # Üret
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if args.append else "w"

    total_ok = 0
    total_fail = 0
    t0 = time.time()

    with open(output_path, mode, encoding="utf-8") as f:
        for domain in domains:
            print(f"\n{'='*50}", flush=True)
            print(f"[{domain.upper()}] {args.samples_per_domain} örnek üretiliyor...", flush=True)
            ok = 0
            for i in range(args.samples_per_domain):
                sample = generate_one_sample(domain, i, domain_prompts[domain])
                if sample:
                    f.write(json.dumps(sample, ensure_ascii=False) + "\n")
                    f.flush()
                    ok += 1
                else:
                    total_fail += 1

                if (i + 1) % 20 == 0:
                    elapsed = time.time() - t0
                    print(f"  [{domain}] {i+1}/{args.samples_per_domain} — başarılı: {ok} — süre: {elapsed:.0f}s", flush=True)

            total_ok += ok
            print(f"  [{domain}] Tamamlandı: {ok}/{args.samples_per_domain}", flush=True)

    elapsed = time.time() - t0
    print(f"\n{'='*50}", flush=True)
    print(f"TOPLAM: {total_ok} başarılı, {total_fail} başarısız — {elapsed:.0f}s", flush=True)
    print(f"Çıktı: {output_path}", flush=True)


if __name__ == "__main__":
    main()
