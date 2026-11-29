"""
Synergy Translator API
Бэкенд системы автоматического перевода текста.
Запуск: uvicorn main:app --reload --port 5000
Документация: http://localhost:5000/docs
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import time
import sys
from pathlib import Path

# Добавляем корень проекта в sys.path, чтобы импортировать модель
sys.path.append(str(Path(__file__).parent.parent))
from model.translator import translate, load_model

# Создаём приложение
app = FastAPI(
    title="Synergy Translator API",
    description=(
        "Система автоматического перевода текста на основе нейросетей "
        "для Университета «Синергия». Модель: Helsinki-NLP/opus-mt-ru-en "
        "(Seq2Seq Transformer)."
    ),
    version="1.0.0",
)

# Разрешаем запросы с фронтенда (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# === Схемы данных (Pydantic) ===
class TranslateRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Текст для перевода (русский язык)",
        examples=["Привет, мир!"]
    )


class TranslateResponse(BaseModel):
    translation: str = Field(..., description="Переведённый текст")
    source_lang: str = Field(default="ru")
    target_lang: str = Field(default="en")
    processing_time: float = Field(..., description="Время обработки в секундах")


# === Эндпоинты ===
@app.on_event("startup")
def startup_event():
    """Загружаем модель при старте сервера, чтобы первый запрос был быстрым."""
    load_model()


@app.get("/")
def root():
    return {
        "service": "Synergy Translator API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health_check():
    """Проверка работоспособности."""
    return {"status": "ok", "model_loaded": True}


@app.post("/translate", response_model=TranslateResponse)
def translate_endpoint(req: TranslateRequest):
    """Переводит текст с русского на английский."""
    start = time.time()
    result = translate(req.text)
    elapsed = time.time() - start

    return TranslateResponse(
        translation=result,
        processing_time=round(elapsed, 3)
    )


# === Запуск для разработки ===
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=5000)