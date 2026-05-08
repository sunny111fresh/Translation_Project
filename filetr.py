import json
import os
import re
from solution_pkg import module1, module2, module3

def get_stats(text):
    """Підрахунок символів, слів та речень"""
    chars = len(text)
    words = len(text.split())
    # Рахуємо речення за знаками завершення (. ! ?)
    sentences = len(re.split(r'[.!?]+', text.strip()))
    return chars, words, sentences

def file_translate():
    # 1. Завантаження конфігурації
    config_path = 'config.json'
    if not os.path.exists(config_path):
        print("Помилка: Конфігураційний файл не знайдено!")
        return

    with open(config_path, 'r', encoding='utf-8') as f:
        cfg = json.load(f)

    filename = cfg['file_name']
    if not os.path.exists(filename):
        print(f"Помилка: Файл з текстом '{filename}' не знайдено!")
        return

    # 2. Аналіз вхідного файлу (п. 11.1)
    with open(filename, 'r', encoding='utf-8') as f:
        full_content = f.read()

    total_chars, total_words, total_sentences = get_stats(full_content)
    file_size = os.path.getsize(filename)

    print(f"Назва файлу: {filename}")
    print(f"Розмір файлу: {file_size} байт")
    print(f"Всього символів: {total_chars}")
    print(f"Всього слів: {total_words}")
    print(f"Всього речень: {total_sentences}")

    # 3. Зчитування тексту з обмеженнями (п. 11.2)
    # Розбиваємо на речення, щоб не "різати" їх посередині, якщо це можливо
    all_sentences = re.split(r'(?<=[.!?])\s+', full_content)
    
    ready_text = ""
    current_chars = 0
    current_words = 0
    current_sentences = 0

    for sent in all_sentences:
        sent_words = len(sent.split())
        
        # Перевірка умов з конфігу
        if (current_chars + len(sent) > cfg['max_chars'] or 
            current_words + sent_words > cfg['max_words'] or 
            current_sentences + 1 > cfg['max_sentences']):
            break
            
        ready_text += sent + " "
        current_chars += len(sent)
        current_words += sent_words
        current_sentences += 1

    # 4. Вибір модуля для перекладу (п. 11.3)
    mod_name = cfg['module']
    if mod_name == "module1":
        mod = module1
    elif mod_name == "module2":
        mod = module2
    else:
        mod = module3

    try:
        translated_text = mod.TransLate(ready_text, "auto", cfg['dest_lang'])
        
        # 5. Вивід результату (п. 11.4 та 11.5)
        if cfg['output'] == "screen":
            print("-" * 30)
            print(f"Мова перекладу: {cfg['dest_lang']}")
            print(f"Використано модуль: {mod_name}")
            print(f"Результат:\n{translated_text}")
        else:
            # Створюємо назву: source_en.txt
            name_part, ext = os.path.splitext(filename)
            out_filename = f"{name_part}_{cfg['dest_lang']}{ext}"
            
            with open(out_filename, 'w', encoding='utf-8') as f:
                f.write(translated_text)
            print("Ok")
            
    except Exception as e:
        print(f"Помилка при перекладі: {e}")

if __name__ == "__main__":
    file_translate()