import os

import streamlit as st
from transformers import pipeline

MODEL_NAME = os.getenv("MODEL_NAME", "distilbert-base-uncased-finetuned-sst-2-english")

st.set_page_config(page_title="Müşteri Yorum Analizi", page_icon="💬", layout="centered")
st.title("💬 AI Destekli Müşteri Yorum Analiz Sistemi")
st.caption("DistilBERT fine-tuned duygu analiz modeli")

@st.cache_resource
def load_model():
    return pipeline("sentiment-analysis", model=MODEL_NAME)

text = st.text_area("Müşteri yorumunu yazın", height=180, max_chars=5000)

if st.button("Analiz Et", type="primary", use_container_width=True):
    if not text.strip():
        st.warning("Lütfen analiz edilecek bir yorum girin.")
    else:
        with st.spinner("Yorum analiz ediliyor..."):
            result = load_model()(text.strip())[0]

        is_positive = str(result["label"]).upper() == "POSITIVE"
        score = float(result["score"])
        positive_score = score if is_positive else 1.0 - score
        negative_score = score if not is_positive else 1.0 - score

        if is_positive:
            st.success("Sonuç: Pozitif")
        else:
            st.error("Sonuç: Negatif")

        c1, c2, c3 = st.columns(3)
        c1.metric("Etiket", "Positive" if is_positive else "Negative")
        c2.metric("Pozitif Skor", f"{positive_score:.1%}")
        c3.metric("Negatif Skor", f"{negative_score:.1%}")
