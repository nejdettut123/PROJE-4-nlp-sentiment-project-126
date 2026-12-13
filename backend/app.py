import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel, Field
from transformers import pipeline

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "distilbert-base-uncased-finetuned-sst-2-english")
API_KEY = os.getenv("API_KEY", "change-me-in-production")

sentiment_pipeline = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global sentiment_pipeline
    sentiment_pipeline = pipeline("sentiment-analysis", model=MODEL_NAME)
    yield
    sentiment_pipeline = None


app = FastAPI(
    title="AI Destekli Müşteri Yorum Analiz Sistemi",
    version="1.0.0",
    lifespan=lifespan,
)


class CommentRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)


class SentimentResponse(BaseModel):
    label: str
    score: float
    positive_score: float
    negative_score: float


def verify_api_key(x_api_key: str | None = Header(default=None)) -> None:
    if not API_KEY or x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Geçersiz veya eksik API anahtarı.",
        )


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL_NAME}


@app.post("/analyze", response_model=SentimentResponse)
def analyze(comment: CommentRequest, _: None = Depends(verify_api_key)):
    if sentiment_pipeline is None:
        raise HTTPException(status_code=503, detail="Model hazır değil.")

    result = sentiment_pipeline(comment.text.strip())[0]
    label_raw = str(result["label"])
    score = float(result["score"])

    is_positive = label_raw.upper() == "POSITIVE"
    positive_score = score if is_positive else 1.0 - score
    negative_score = score if not is_positive else 1.0 - score

    return SentimentResponse(
        label="positive" if is_positive else "negative",
        score=score,
        positive_score=positive_score,
        negative_score=negative_score,
    )
