from googletrans import Translator, LANGUAGES

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        translator = Translator()
        # scr може бути 'auto' або кодом ISO-639
        res = translator.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        translator = Translator()
        det = translator.detect(text)
        if set == "lang":
            return det.lang
        elif set == "confidence":
            return str(det.confidence)
        else:
            return f"Мова: {det.lang}, Коефіцієнт: {det.confidence}"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def CodeLang(lang: str) -> str:
    # Перевіряємо, чи це код (наприклад, 'en') чи назва (наприклад, 'english')
    lang = lang.lower()
    if lang in LANGUAGES: # Якщо ввели код
        return LANGUAGES[lang]
    
    # Шукаємо код за назвою
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
            
    return "Помилка: мову не знайдено"

def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        header = f"{'N':<3} {'Language':<15} {'ISO-639 code':<12}"
        if text:
            header += f" {'Text':<20}"
        
        lines = [header, "-" * len(header)]
        translator = Translator()
        
        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            row = f"{i:<3} {name.capitalize():<15} {code:<12}"
            if text:
                translated = translator.translate(text, dest=code).text
                row += f" {translated}"
            lines.append(row)
        
        output_data = "\n".join(lines)
        
        if out == "screen":
            print(output_data)
        elif out == "file":
            with open("languages_list.txt", "w", encoding="utf-8") as f:
                f.write(output_data)
        
        return "Ok"
    except Exception as e:
        return f"Помилка: {e}"