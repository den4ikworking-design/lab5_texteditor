"""Графический интерфейс на Tkinter."""
import tkinter as tk
from tkinter import filedialog, messagebox

from editor.core import Document
from editor.fileio import open_file, save_file


class EditorApp:
    """Главное окно редактора."""

    def __init__(self):
        self.doc = Document()
        self.root = tk.Tk()
        self.root.title("Текстовый редактор")
        self.text = tk.Text(self.root, wrap="word", undo=True)
        self.text.pack(fill="both", expand=True)
        self._build_menu()

    def _build_menu(self):
        menu = tk.Menu(self.root)
        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Открыть...", command=self.open)
        file_menu.add_command(label="Сохранить как...", command=self.save)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.destroy)
        menu.add_cascade(label="Файл", menu=file_menu)
        self.root.config(menu=menu)

    def open(self):
        path = filedialog.askopenfilename()
        if path:
            self.text.delete("1.0", "end")
            self.text.insert("1.0", open_file(path))
            self.doc.path = path

    def save(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            save_file(path, self.text.get("1.0", "end-1c"))
            messagebox.showinfo("Редактор", "Файл сохранён")

    def run(self):
        self.root.mainloop()
