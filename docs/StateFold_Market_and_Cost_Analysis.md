# StateFold — Pazar, Gerçek Maliyet, Rakip Analizi ve Stratejik Amaç (Doküman 2)

> **Bu Dokümanın Amacı:** İlk doküman ([StateFold_Master_Plan.md](file:///C:/Users/theay/OneDrive/Desktop/GenText/docs/StateFold_Master_Plan.md)) teknik mimariyi ve sunum görsellerini verir. Bu 2. doküman ise **"Biz bunu tam olarak neden yapıyoruz, piyasadaki gerçek fiyatlar/rakipler ne, 100 kişilik bir şirkete ne kadar para kazandırırız?"** sorularını **web'den doğrulanmış gerçek piyasa verileriyle** yanıtlar.

---

## BÖLÜM 1: Bu Projenin Asıl Amacı Nedir?

Bugün yapay zeka dünyasında iki ayrı uç var:
1. **Dev Genel Modeller (Claude, GPT, DeepSeek):** Çok zekiler ama pahalılar, yavaşlar ve her seferinde önlerine 50.000 tokenlık ham dosya/belge/log atılıyor.
2. **Eski Yardımcı Parçalar (Embeddings, Vektör DB, Rerank, Mem0, Morph):** Her biri tek bir iş yapıyor; şirketler bunların hepsini birbirine bantlayıp 4–5 farklı yere fatura ödüyor ve verisini dış buluta çıkarıyor.

**StateFold'un Tek Amacı:**
Şirketlerin mevcut yapay zekalarının (Claude Code, Codex, DeepSeek, CRM/Destek botları) önüne oturan **tek bir ultra-hafif yerel çekirdek (<300 MB VRAM, 1000+ TPS hedef)** olmak.
- Eski bilgiyi silip yeniyi tutar (**Vektör DB + Mem0 ihtiyacını bitirir**),
- 50.000 tokenı 800 tokene katlar (**Rerank ihtiyacını bitirir, LLM API faturasını %80+ keser**),
- Basit işleri büyük modele hiç göndermeden tek geçişte çözer (**Decisions ihtiyacını bitirir**).

---

## BÖLÜM 2: Web'den Alınan Gerçek Piyasa ve Rakip Fiyatları

Aşağıdaki tüm fiyatlar güncel kamuya açık API ve SaaS tarifelerinden alınmıştır:

### 2.1 Büyük Dil Modelleri (Ajanların Arka Plan Maliyeti)

| Sağlayıcı / Model | Girdi (1M Token) | Önbellekli Girdi (Cached) | Çıktı (1M Token) | Not |
|---|---|---|---|---|
| **Anthropic Claude Sonnet** | **$2.00** | ~$0.10 | **$10.00** | Claude Code varsayılan iş gücü |
| **Anthropic Claude Opus** | **$4.00** | ~$0.20 | **$20.00** | Ağır mimari/kodlama görevleri |
| **OpenAI GPT-4o** | **$2.50** | $1.25 | **$10.00** | Genel kurumsal API |
| **DeepSeek-Pro** | **$0.66 – $1.32** | $0.022 – $0.044 | **$1.98 – $3.96** | Peak/Off-peak tarifeli |
| **DeepSeek-Flash** | **$0.15 – $0.30** | $0.003 – $0.006 | **$0.60 – $1.20** | Ucuz/hızlı katman |

### 2.2 Eski RAG Zincirinin Parça Başına Fiyatları

| Katman | Gerçek Ürün / Sağlayıcı | Gerçek Fiyat | Yapısal Sınırı |
|---|---|---|---|
| **Embeddings** | OpenAI `text-embedding-3-small` | **$0.02 / 1M token** | Sadece vektör çıkarır, çelişki çözemez |
| **Embeddings** | OpenAI `text-embedding-3-large` | **$0.13 / 1M token** | Güncelleme yapamaz, kör indeks |
| **Vektör DB** | Pinecone Serverless | **$0.33 / GB / ay** + okuma/yazma ücreti (Standard min **$50/ay**, Enterprise min **$500/ay**) | Ayrı bulut servisi, eski veri temizlenmezse çöp döner |
| **Vektör DB** | Qdrant Cloud | Saatlik **vCPU + RAM + Disk** faturalaması | RAM bağımlı olduğu için veri büyüdükçe pahalanır |
| **Rerank** | Cohere Rerank 3.5 | **$2.00 / 1.000 arama** ($0.002/sorgu) | 4K bağlam sınırı; metni kısaltmaz, sadece sıralar |

### 2.3 Doğrudan Rakipler (Kodlama Ajanları, Fast-Apply & Hafıza Katmanları)

| Rakip | Ne Yapıyor? | Gerçek Fiyatı | StateFold Karşısındaki Zayıflığı |
|---|---|---|---|
| **Claude Code (Doğrudan)** | Terminal kodlama ajanı | Görev başı **400K – 2M token** (**$0.33–$0.50/görev**); aktif geliştirici başı **$13–$15/gün** (**~$150–$250/ay**) | Her turda dev repo okuyup çok pahalıya mal olur |
| **Cursor** | AI kod editörü + Fast Apply | Plus **$8/ay**, Premium **$30/ay**, Super **$100/ay**, Ultra **$200/ay** | Editör içi kapalı ekosistem; şirket içi altyapıya/ERP'ye gömülmez |
| **Morph LLM (`morph-v3-fast`)** | Fast Apply (10.500+ tok/s) & Compaction API | **$0.80 / 1M girdi**, **$1.20 / 1M çıktı** | Bulut API'sidir (veri dışarı çıkar); canlı durum grafiği + decision tek geçişi yoktur |
| **Mem0** | Ajanlar için kalıcı hafıza katmanı | Starter **~$19/ay**, Pro **~$249/ay**, Enterprise özel | Altında hâlâ **harici LLM API anahtarı + Vektör DB** gerektirir |

---

## BÖLÜM 3: Gerçekçi Maliyet Simülasyonu (Eski Sistem vs StateFold)

### Senaryo A: 100 Yazılımcılı Şirket (Claude Code / Codex Kullanıyor)
Gerçek saha verisine göre aktif bir yazılımcı Claude Code ile günde **$13–$15** (ayda ortalama **~$200**) token yakıyor (görev başı 400K–2M token).

- **Mevcut Durum (StateFold Yok):**
  - 100 yazılımcı × $200/ay = **$20.000 / ay** (**$240.000 / yıl**).
  - Üstüne şirket içi kod/log vektör araması için Pinecone Enterprise ($500/ay) + Rerank + Embeddings = **~$21.000 / ay**.

- **StateFold Takıldığında (Hedef Etki):**
  1. Gereksiz dosya okuma ve log gürültüsü %80–85 budanır (`50K → 800 token`).
  2. Basit bul-değiştir ve yönlendirme işleri büyük LLM'e hiç gitmeden yerelde çözülür.
  3. Pinecone + Cohere Rerank + OpenAI Embed faturaları **sıfırlanır ($0)**.
  4. Büyük LLM API faturası **~$20.000/ay → ~$3.500–$5.000/ay** bandına iner.
  - **Net Tasarruf:** Ayda **~$15.000+**, yılda **~$180.000+** sadece tek şirketten!
  - Üstelik şirketin kaynak kodu **%100 kendi sunucusunda** kalır.

### Senaryo B: Ayda 5 Milyon Müşteri Destek / Belge Sorgusu Alan Kurumsal Firma
- **Eski 4'lü Zincir (Aylık):**
  - Cohere Rerank 3.5 (5M arama × $2/1000) = **$10.000 / ay** (tek başına sadece sıralama!)
  - Pinecone Enterprise + okuma/yazma = **~$1.000+ / ay**
  - Büyük LLM (Sonnet / GPT-4o, ortalama 15K girdi token × 5M) = **$150.000+ / ay**
- **StateFold ile:**
  - Taleplerin %70–75'i tek yerel GPU üzerinde **0 TL ek API maliyetiyle** çözülür.
  - Rerank + Vektör DB = **$0**.
  - Büyük LLM'e giden %25'lik kısma 15K yerine 800 token gider → **%90+ toplam fatura düşüşü**.

---

## BÖLÜM 4: Neden Rakipler Bunu Yapamıyor? (Rekabet Avantajı)

1. **Tek Parça vs 4 Parça:** Mem0 sadece hafıza, Cohere sadece rerank, Morph sadece fast-apply/compaction, Pinecone sadece depo satıyor. StateFold **4 işi tek bir 150M–300M modelin tek ileri geçişinde** birleştiriyor.
2. **Sıfır Bulut / Sıfır KVKK Riski:** Bankalar, savunma, hukuk ve büyük yazılım şirketleri kaynak kodunu veya müşteri TCKN/IBAN bilgisini Morph/Mem0/Pinecone bulutuna göndermek istemiyor. StateFold **<300 MB VRAM** ile şirketin en ucuz mevcut sunucusunda bile çalışıyor.
3. **OpenRouter'da Yeni Kategori:** Mevcut OpenRouter kategorileri (`Text`, `Embeddings`, `Rerank`, `Decisions`) içinde **"tek geçişte yaşayan hafıza + bağlam katlama + yönlendirme"** yapan ayrı bir kategori yok. StateFold bu kategoriyi açabilecek ilk mimaridir.

---

## BÖLÜM 5: B2B Satış ve Fiyatlandırma Modeli

Şirketlere "token satmak" yerine **tasarruftan pay alma veya sabit on-premise lisans** çok daha kârlıdır:

1. **Geliştirici / Harness Paketi (KOBİ & Yazılım Ekipleri):**
   - Koltuk başı **$15–$25 / ay** (müşterinin $200/ay'lık Claude/Codex faturasını $40'a düşürdüğü için kendini ilk haftadan öder).
2. **Kurumsal On-Premise Sunucu Lisansı (Banka, E-Ticaret, Telekom):**
   - Sunucu/GPU başı **$1.500 – $5.000 / ay** veya yıllık kurumsal lisans (sınırsız yerel işlem, sıfır bulut sızıntısı, KVKK uyumlu).
3. **Açık Çekirdek + Ücretli Sektör Adaptörleri (Open-Core):**
   - Temel motor açık kaynak / OpenRouter'da vitrin; **Hukuk, Finans, SOC Güvenlik ve ERP** için özel eğitilmiş 16K sözlüklü ince-ayarlı çekirdekler ticari lisanslı.

---

## BÖLÜM 6: Bu Repodaki Mevcut Durum ve Sonraki Adım

- **Öğretmen Model Hazır:** `chat_app/runtime/models/dripfore-turboX.gguf` (42L, 5.00 GiB, 3.3 GB VRAM, mantık & kodlama `%100` ölçülü) veri fabrikası için hazır.
- **Sıradaki Teknik Adım:**
  1. `Dripfore-TurboX` ile 1.000+ adet `(50K ham bağlam → StateFold JSON)` sentetik+gerçek git/belge eğitim verisi üretmek.
  2. 16K özel sözlüklü 150M–300M öğrenci modeli SFT + GRPO ile eğitip gerçek hız (`TPS`), VRAM (`MB`) ve kayıpsızlık (`%`) testlerini ölçmek.
