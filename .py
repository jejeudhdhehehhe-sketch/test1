import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
from datetime import datetime

class TrainingPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.filename = "trainings.json"
        self.data = self.load_data()

        # Поля ввода
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack()

        tk.Label(frame_input, text="Дата (ДД.ММ.ГГГГ):").grid(row=0, column=0)
        self.entry_date = tk.Entry(frame_input)
        self.entry_date.insert(0, datetime.now().strftime("%d.%m.%Y"))
        self.entry_date.grid(row=0, column=1)

        tk.Label(frame_input, text="Тип:").grid(row=1, column=0)
        self.entry_type = ttk.Combobox(frame_input, values=["Силовая", "Кардио", "Йога", "Плавание"])
        self.entry_type.grid(row=1, column=1)

        tk.Label(frame_input, text="Длительность (мин):").grid(row=2, column=0)
        self.entry_duration = tk.Entry(frame_input)
        self.entry_duration.grid(row=2, column=1)

        tk.Button(frame_input, text="Добавить тренировку", command=self.add_training).grid(row=3, columnspan=2, pady=10)

        # Фильтры
        frame_filter = tk.LabelFrame(root, text="Фильтрация", padx=10, pady=5)
        frame_filter.pack(fill="x", padx=10)

        tk.Label(frame_filter, text="По типу:").pack(side="left")
        self.filter_type = tk.Entry(frame_filter, width=10)
        self.filter_type.pack(side="left", padx=5)
        self.filter_type.bind("<KeyRelease>", lambda e: self.update_table())

        # Таблица
        self.tree = ttk.Treeview(root, columns=("Date", "Type", "Duration"), show='headings')
        self.tree.heading("Date", text="Дата")
        self.tree.heading("Type", text="Тип")
        self.tree.heading("Duration", text="Длительность (мин)")
        self.tree.pack(padx=10, pady=10)

        self.update_table()

    def validate(self, date_str, duration_str):
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
            if int(duration_str) <= 0:
                raise ValueError
            return True
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты (ДД.ММ.ГГГГ) или длительности (>0)")
            return False

    def add_training(self):
        d, t, dur = self.entry_date.get(), self.entry_type.get(), self.entry_duration.get()
        if self.validate(d, dur):
            self.data.append({"date": d, "type": t, "duration": dur})
            self.save_data()
            self.update_table()
            self.entry_duration.delete(0, tk.END)

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        f_type = self.filter_type.get().lower()
        for item in self.data:
            if f_type in item['type'].lower():
                self.tree.insert("", "end", values=(item['date'], item['type'], item['duration']))

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingPlanner(root)
    root.mainloop()
