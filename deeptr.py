from solution_pkg.module3 import TransLate, LangDetect, CodeLang

def main():
    print(f"--- Демонстрація модуля 3 (DeepTranslator + LangDetect) ---")
    
    # Використаємо довший текст для точного визначення мови
    text = "Përshëndetje! Ky është një tekst në gjuhën shqipe." # Албанська
    
    # 1. Визначення мови
    lang = LangDetect(text, "lang")
    print(f"1. Визначена мова (ISO-639): {lang}")
    
    # 2. Переклад на українську
    translated = TransLate(text, lang, "uk")
    print(f"2. Переклад на українську: {translated}")
    
    # 3. Отримання повної назви мови
    full_name = CodeLang(lang)
    print(f"3. Повна назва мови для коду '{lang}': {full_name}")

if __name__ == "__main__":
    main()