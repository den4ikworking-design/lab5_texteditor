"""Ядро редактора: хранение и правка текста."""


class Document:
    """Текстовый документ в памяти."""

    def __init__(self, text=""):
        self.text = text
        self.path = None
        self.modified = False
        self._history = []

    def insert(self, pos, s):
        """Вставить строку s в позицию pos."""
        self._history.append(self.text)
        self.text = self.text[:pos] + s + self.text[pos:]
        self.modified = True

    def delete(self, start, end):
        """Удалить символы с позиции start до end."""
        self._history.append(self.text)
        self.text = self.text[:start] + self.text[end:]
        self.modified = True

    def __len__(self):
        return len(self.text)

    def undo(self):
        """Отменить последнее изменение."""
        if self._history:
            self.text = self._history.pop()
            self.modified = True
