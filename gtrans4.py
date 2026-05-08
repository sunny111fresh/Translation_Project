from solution_pkg.module1 import TransLate, LangDetect, CodeLang, LanguageList

def main():
    print(f"{'='*50}")
    print("Демонстрація роботи модуля 1 (googletrans)")
    print(f"{'='*50}\n")

    # 1. Тест TransLate
    text = "Добрий день"
    translated = TransLate(text, "uk", "en")
    print(f"1. Переклад '{text}' (uk -> en): {translated}")

    # 2. Тест LangDetect
    detection = LangDetect(text, "all")
    print(f"2. Визначення мови: {detection}")

    # 3. Тест CodeLang (назва -> код)
    code = CodeLang("English")
    print(f"3. Код для мови 'English': {code}")

    # 4. Тест CodeLang (код -> назва)
    name = CodeLang("fr")
    print(f"4. Назва для коду 'fr': {name}")

    print("\n5. Вивід таблиці мов (LanguageList):")
    result = LanguageList("screen", "Добрий день")
    print(f"\nСтатус виконання: {result}")

if __name__ == "__main__":
    main()