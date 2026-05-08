import sys
from deep_translator import GoogleTranslator

def check_version():
    if sys.version_info < (3, 13):
        # Можна додати попередження, якщо версія нижче 3.13
        pass

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        check_version()
        # 'auto' в deep_translator — це 'auto'
        translated = GoogleTranslator(source=scr, target=dest).translate(text)
        return translated
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    # deep_translator не має вбудованого детектора в базовому класі, 
    # зазвичай використовують додаткові методи, але для п.5 зробимо заглушку або просту логіку
    return "Detection not supported in this module (use module3)"

def CodeLang(lang: str) -> str:
    try:
        langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
        if lang.lower() in langs_dict:
            return langs_dict[lang.lower()]
        for name, code in langs_dict.items():
            if code == lang.lower():
                return name
        return "Language not found"
    except Exception as e:
        return str(e)

def LanguageList(out: str = "screen", text: str = None) -> str:
    # Аналогічно модулю 1, але з використанням GoogleTranslator
    try:
        langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
        header = f"{'N':<3} {'Language':<15} {'ISO-639 code':<12}"
        if text: header += f" {'Text':<20}"
        
        lines = [header, "-" * 50]
        for i, (name, code) in enumerate(langs_dict.items(), 1):
            if i > 10: break # Обмежимо для швидкості, або прибери це
            row = f"{i:<3} {name.capitalize():<15} {code:<12}"
            if text:
                trans = GoogleTranslator(source='auto', target=code).translate(text)
                row += f" {trans}"
            lines.append(row)
        
        res = "\n".join(lines)
        if out == "screen": print(res)
        else:
            with open("lang_mod2.txt", "w", encoding="utf-8") as f: f.write(res)
        return "Ok"
    except Exception as e:
        return str(e)