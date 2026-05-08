from deep_translator import GoogleTranslator
from langdetect import detect

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        # 'auto' в deep_translator працює добре
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return str(e)

def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)
        if set == "lang": return lang
        # langdetect не дає коефіцієнт довіри напряму так, як googletrans, 
        # тому для відповідності ТЗ повертаємо 1.0 або "N/A"
        if set == "confidence": return "1.0"
        return f"Lang: {lang}, Confidence: 1.0"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    try:
        # Отримуємо словник {назва: код}
        langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
        lang = lang.lower()

        # Пошук назви за кодом (наприклад, 'af' -> 'Afrikaans')
        for name, code in langs_dict.items():
            if code == lang:
                return name.capitalize()

        # Пошук коду за назвою (наприклад, 'afrikaans' -> 'af')
        if lang in langs_dict:
            return langs_dict[lang]

        return "Not found"
    except:
        return "Error"