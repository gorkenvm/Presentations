# LLM Temel Kavramlar

DLtoAI programının **LLM temel kavramlar** uygulama dersi. [`DLtoAI/LLM`](../LLM) klasöründeki MasterClass atölyesinden (attention, few-shot, fine-tune) ayrıdır; bu ders bir LLM API'siyle çalışmanın temellerini kodla gösterir.

Teoride gördüğümüz kavramları tek bir örnek üzerinden koda döküyoruz: **Örnek Akademi için bir FAQ asistanı** (kurgusal).

**Görsel anlatım sayfası (tarayıcıda açılır):** [LLM_Temel_Kavramlar.html](https://htmlpreview.github.io/?https://github.com/gorkenvm/Presentations/blob/main/DLtoAI/LLMTemelKavramlar/LLM_Temel_Kavramlar.html)

## İçerik

| Bölüm | Konu |
|---|---|
| 0 | Hazırlık: `.env`, client'lar, `ask()` fonksiyonu |
| 1 | İlk API çağrısı: OpenAI ve OpenRouter, mesaj rolleri, hafıza, token ve maliyet, response'un içi, `n`, `stream` |
| 2 | Parametreler: `logprobs`, `temperature`, `top_p`, `max_tokens`, `seed`, reasoning modelleri |
| 3 | Structured output: prompt, JSON mode, Pydantic schema, modellerin karşılaştırması |
| 4 | Embedding, cosine similarity, chunking (`chunk_size`, `overlap`), retrieval, recall@k, mini RAG |
| 5 | Model seçimi: aynı RAG, farklı modeller, LLM-as-judge |
| ★ | Tool calling (gerçek hava durumu, Open-Meteo), lokal model (Ollama + Qwen3) |

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `LLM_Temel_Kavramlar.ipynb` | Ders notebook'u (kod) |
| `LLM_Temel_Kavramlar.html` | Görsel anlatım sayfası (açıklamalar, diyagramlar, simülatörler) |
| `helpers.py` | Renkli çıktı yardımcıları (LLM konusu değil) |
| `data/` | FAQ dokümanı, test soruları, müşteri mesajları |
| `postman/` | Open-Meteo istekleri için Postman koleksiyonu |
| `.env.example` | API anahtarı şablonu |
| `BENI_OKU.html` | Klasör rehberi ve kurulum adımları |

## Kendi bilgisayarında çalıştırmak

1. Klasörü indir (repo'yu klonla ya da ZIP olarak indir).
2. `pip install -r requirements.txt`
3. `.env.example` dosyasını `.env` olarak kopyala, `OPENAI_API_KEY` ve `OPENROUTER_API_KEY` değerlerini yaz. **`.env` dosyasını kimseyle paylaşma, git'e ekleme.**
4. Notebook'u bu klasörün içinden aç (VS Code önerilir) ve hücreleri sırayla çalıştır.

Notlar: 2.6 hücresi bilerek hata verir (emekliye ayrılmış model). Model adları ve fiyatlar atölye tarihinde geçerli olanlardır; değişebilir. ★2 için [Ollama](https://ollama.com) ve `ollama pull qwen3:1.7b` gerekir.
