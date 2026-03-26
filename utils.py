def check_number(n):
    half = n // 2
    is_even = (half % 2 == 0)
    ends_with_3 = str(half).endswith("3")
    return half, is_even, ends_with_3


def translate(text, lang):
    translations = {
        "uk": {
            "enter_number": "Введіть ціле число n:",
            "enter_lang": "Введіть мову інтерфейсу:",
            "saved": "Дані збережено в файл",
            "result_even": "Число {n} є парним.",
            "result_not_even": "Число {n} не є парним, закінчується цифрою 3."
        },
        "en": {
            "enter_number": "Enter integer n:",
            "enter_lang": "Enter interface language:",
            "saved": "Data saved to file",
            "result_even": "Number {n} is even.",
            "result_not_even": "Number {n} is not even, ends with digit 3."
        }
    }

    if lang not in translations:
        lang = "uk"

    return translations[lang].get(text, text)