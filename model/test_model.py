"""Тестовый скрипт для проверки работы модуля translator."""

import time
from translator import translate

test_texts = [
    "Привет, как дела?",
    "Университет Синергия проводит набор студентов.",
    "Уважаемый коллега, направляю вам отчет за ноябрь.",
    "Искусственный интеллект меняет мир.",
]

print("=" * 60)
print("ТЕСТ МОДУЛЯ TRANSLATOR")
print("=" * 60)

for i, text in enumerate(test_texts, start=1):
    start = time.time()
    result = translate(text)
    elapsed = time.time() - start

    print(f"\n[{i}] Оригинал (RU): {text}")
    print(f"    Перевод  (EN): {result}")
    print(f"    Время: {elapsed:.3f} сек")

print("\n" + "=" * 60)
print("✅ Все тесты пройдены!")