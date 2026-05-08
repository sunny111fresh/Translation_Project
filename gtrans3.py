from solution_pkg.module2 import TransLate, LangDetect, CodeLang, LanguageList
import sys

def main():
    print(f"--- Демонстрація модуля 2 (deep_translator) ---")
    print(f"Версія Python: {sys.version}")
    
    # Тест перекладу
    text = "Goeie dag"
    print(f"Переклад '{text}' на українську: {TransLate(text, 'auto', 'uk')}")
    
    # Тест визначення мови (в модулі 2 ми казали, що це через модуль 3, 
    # але тут виведемо статус)
    print(f"Статус детекції: {LangDetect(text)}")
    
    # Тест кодів мов
    print(f"Код для 'French': {CodeLang('French')}")
    
    # Список мов
    print("\nВивід списку мов (перші 10):")
    LanguageList("screen", "Hello")

if __name__ == "__main__":
    main()