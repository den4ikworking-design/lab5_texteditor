# Текстовый редактор

Учебный проект: простой текстовый редактор на Python (Tkinter).

## Структура

- `main.py` – точка входа
- `editor/core.py` – ядро: хранение и правка текста
- `editor/fileio.py` – открытие и сохранение файлов
- `editor/ui.py` – графический интерфейс
- `tests/` – автоматические тесты

## Запуск

Требуется Python 3.8+ с установленным Tkinter.

    python main.py

## Тесты

    python -m unittest discover -s tests -t . 