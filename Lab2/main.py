import asyncio
from googletrans import Translator
from googletrans.constants import LANGUAGES

translator = Translator()

async def TransLate(text: str, lang: str) -> str:
    try:
        code = CodeLang(lang)
        if code is None:
            return "Помилка: мову не знайдено."
        result = await translator.translate(text, dest=code)
        return result.text
    except Exception as ex:
        return f"Помилка перекладу: {ex}"

async def LangDetect(txt: str):
    try:
        detection = await translator.detect(txt)
        return f"Detected(lang={detection.lang}, confidence={detection.confidence})"
    except Exception as ex:
        return f"Помилка визначення мови: {ex}"

def CodeLang(lang: str) -> str | None:
    lang = lang.strip().lower()

    if lang in LANGUAGES:
        return lang

    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code

    return None

def ShowLanguages():
    print("\nСписок усіх доступних мов:\n")
    for code, name in LANGUAGES.items():
        print(f"{code} — {name}")
    print("\n(Можна вводити як назву мови, так і код)\n")

async def main():
    while True:
        print("\n---------------- МЕНЮ ----------------")
        print("1 — Перекласти текст")
        print("2 — Визначити мову тексту")
        print("3 — Отримати код/назву мови")
        print("4 — Показати список доступних мов")
        print("0 — Вихід")
        choice = input("Ваш вибір: ")

        if choice == "1":
            txt = input("Введіть текст: ")
            lang = input("Введіть мову перекладу (код або назва): ")
            translation = await TransLate(txt, lang)
            print("Переклад:", translation)

        elif choice == "2":
            txt = input("Введіть текст: ")
            detection = await LangDetect(txt)
            print(detection)

        elif choice == "3":
            lang = input("Введіть мову (код або назву): ")
            code = CodeLang(lang)
            if code is None:
                print("Мова не знайдена.")
            else:
                print(f"Код мови: {code}, назва: {LANGUAGES[code]}")

        elif choice == "4":
            ShowLanguages()

        elif choice == "0":
            print("Роботу завершено.")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    asyncio.run(main())
