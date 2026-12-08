"""Ядро редактора: хранение и правка текста. (Задача Манова Т.)"""


class Document:
    """Текстовый документ в памяти."""

    def __init__(self, text=""):
        self.text = text
        self.path = None
        self.modified = False

    def insert(self, pos, s):
        """Вставить строку s в позицию pos."""
        raise NotImplementedError  # TODO: Манов Т.

    def delete(self, start, end):
        """Удалить символы с позиции start до end."""
        raise NotImplementedError  # TODO: Манов Т.

    def undo(self):
        """Отменить последнее изменение."""
        raise NotImplementedError  # TODO: Манов Т.
