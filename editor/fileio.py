"""Работа с файлами."""


def open_file(path):
    """Прочитать файл в кодировке UTF-8 и вернуть текст."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def save_file(path, text):
    """Записать текст в файл в кодировке UTF-8."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
