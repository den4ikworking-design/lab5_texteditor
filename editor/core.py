"""Ядро редактора: хранение и правка текста. (Задача Манова Т.В)"""

class Document:
    """Текстовый документ в памяти."""

    def __init__(self, text=""):
        self.text = text
        self.path = None
        self.modified = False
        self._history = []  # Список для хранения истории изменений

    def insert(self, pos, s):
        """Вставить строку s в позицию pos."""
        self._history.append(self.text)  # Сохраняем текущее состояние
        self.text = self.text[:pos] + s + self.text[pos:]
        self.modified = True

    def delete(self, start, end):
        """Удалить символы с позиции start до end."""
        self._history.append(self.text)  # Сохраняем текущее состояние
        self.text = self.text[:start] + self.text[end:]
        self.modified = True

    def __len__(self):
        return len(self.text)

    def undo(self):
        """Отменить последнее изменение."""
        if self._history:
            self.text = self._history.pop()  # Достаем предыдущую версию
            self.modified = True
