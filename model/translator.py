"""
Модуль перевода текста на основе нейросети Helsinki-NLP/opus-mt-ru-en.
Архитектура: Seq2Seq (Transformer, encoder-decoder).
"""
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Глобальные переменные для модели (загружаются один раз)
tokenizer = None
model = None
MODEL_NAME = "Helsinki-NLP/opus-mt-ru-en"


def load_model():
    """Загружает модель и токенизатор в память. Вызывается один раз."""
    global tokenizer, model
    if model is None:
        print(f"⏳ Загрузка модели: {MODEL_NAME}...")
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
        print("✅ Модель загружена!")


def translate(text: str, max_length: int = 400) -> str:
    """
    Переводит текст с русского на английский.

    Args:
        text: Исходный текст (RU)
        max_length: Максимальная длина последовательности

    Returns:
        Переведённый текст (EN)
    """
    load_model()  # Ленивая загрузка — при первом вызове

    # Токенизация: текст -> числа (input_ids)
    inputs = tokenizer(
        text,
        return_tensors="pt",
        padding=True,
        truncation=True,
        max_length=max_length
    )

    # Генерация: числа -> числа (output_ids) через encoder-decoder
    outputs = model.generate(**inputs, max_length=max_length)

    # Декодирование: числа -> текст
    return tokenizer.decode(outputs[0], skip_special_tokens=True)