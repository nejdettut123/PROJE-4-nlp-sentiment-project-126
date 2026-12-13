import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
API_KEY = os.getenv("API_KEY", "change-me-in-production")

st.set_page_config(page_title="Müşteri Yorum Analizi", page_icon="💬", layout="centered")
st.title("💬 AI Destekli Müşteri Yorum Analiz Sistemi")
st.caption("DistilBERT fine-tuned duygu analiz modeli")

text = st.text_area("Müşteri yorumunu yazın", height=180, max_chars=5000)

if st.button("Analiz Et", type="primary", use_container_width=True):
    if not text.strip():
        st.warning("Lütfen analiz edilecek bir yorum girin.")
    else:
        try:
            with st.spinner("Yorum analiz ediliyor..."):
                response = requests.post(
                    f"{API_URL.rstrip('/')}/analyze",
                    json={"text": text.strip()},
                    headers={"X-API-Key": API_KEY},
                    timeout=60,
                )
            response.raise_for_status()
            result = response.json()

            if result["label"] == "positive":
                st.success("Sonuç: Pozitif")
            else:
                st.error("Sonuç: Negatif")

            c1, c2, c3 = st.columns(3)
            c1.metric("Etiket", result["label"].capitalize())
            c2.metric("Pozitif Skor", f"{result['positive_score']:.1%}")
            c3.metric("Negatif Skor", f"{result['negative_score']:.1%}")
        except requests.RequestException as exc:
            st.error(f"API bağlantı hatası: {exc}")
