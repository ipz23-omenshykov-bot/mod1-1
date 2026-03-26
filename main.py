import os
from utils import check_number, translate

FILE_NAME = "MyData.txt"


def read_data():
    if not os.path.exists(FILE_NAME):
        return None, None

    try:
        with open(FILE_NAME, "r") as f:
            lines = f.readlines()
            n = int(lines[0].strip())
            lang = lines[1].strip()
            return n, lang
    except:
        return None, None


def write_data(n, lang):
    with open(FILE_NAME, "w") as f:
        f.write(f"{n}\n{lang}")


def main():
    n, lang = read_data()

    if n is None:
        n = int(input("Введіть ціле число n: "))
        lang = input("Введіть мову інтерфейсу: ")

        if n < 0:
            n = abs(n)

        write_data(n, lang)
        print("Дані збережено в файл")
        return

    if lang not in ["uk", "en"]:
        lang = "uk"

    print(f"Мова: {lang}")
    print(f"Ціле число n: {n}")

    half, is_even, ends_with_3 = check_number(n)

    print(f"{n}/2={half}")

    if is_even:
        print(translate("result_even", lang).format(n=half))
    else:
        print(translate("result_not_even", lang).format(n=half))


if __name__ == "__main__":
    main()