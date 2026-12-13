# AI Destekli Müşteri Yorum Analiz Sistemi

DistilBERT tabanlı müşteri yorumu duygu analiz uygulaması.

## Çalıştırma

```powershell
# Sanal ortamı hazırlayın
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# API anahtarı dosyası
Copy-Item .env.example .env

# FastAPI backend
uvicorn backend.app:app --reload --host 0.0.0.0 --port 8000

# Yeni terminal: Streamlit arayüzü
streamlit run streamlit_app.py
```

API dokümantasyonu: http://127.0.0.1:8000/docs

## Deployment

Streamlit Cloud üzerinde ana dosya olarak `streamlit_app.py` seçilir. Hugging Face model ilk açılışta indirileceği için ilk analiz birkaç dakika sürebilir.

GitHub Secrets veya Streamlit Secrets kullanmayın; `.env` dosyası repoya eklenmez.

## API anahtarı

Varsayılan anahtar yalnızca yerel geliştirme içindir. Üretimde `.env` içindeki `API_KEY` güçlü ve rastgele bir değerle değiştirilmelidir.
