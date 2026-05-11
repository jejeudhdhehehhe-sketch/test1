import json
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

DATA_FILE = "data.json"


class TrainingPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.root.geometry("750x500")

        self.trainings = []

        self.create_widgets()
        self.load_data_auto()

    def create_widgets(self):
        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Дата (YYYY-MM-DD):").grid(row=0, column=0, padx=5, pady=5)
        self.date_entry = tk.Entry(form_frame)
        self.date_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Тип тренировки:").grid(row=1, column=0, padx=5, pady=5)
        self.type_entry = tk.Entry(form_frame)
        self.type_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Длительность (мин):").grid(row=2, column=0, padx=5, pady=5)
        self.duration_entry = tk.Entry(form_frame)
        self.duration_entry.grid(row=2, column=1, padx=5, pady=5)

        add_button = tk.Button(
            form_frame,
            text="Добавить тренировку",
            command=self.add_training,
            bg="lightgreen"
        )
        add_button.grid(row=3, column=0, columnspan=2, pady=10)

        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=10)

        tk.Label(search_frame, text="Поиск по типу:").grid(row=0, column=0, padx=5)
        self.search_type = tk.Entry(search_frame)
        self.search_type.grid(row=0, column=1, padx=5)

        tk.Label(search_frame, text="Поиск по дате:").grid(row=0, column=2, padx=5)
        self.search_date = tk.Entry(search_frame)
        self.search_date.grid(row=0, column=3, padx=5)

        search_button = tk.Button(
            search_frame,
            text="Найти",
            command=self.search_trainings,
            bg="lightblue"
        )
        search_button.grid(row=0, column=4, padx=10)

        show_all_button = tk.Button(
            search_frame,
            text="Показать все",
            command=self.refresh_table
        )
        show_all_button.grid(row=0, column=5, padx=5)

        columns = ("date", "type", "duration")

        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")

        self.tree.heading("date", text="Дата")
        self.tree.heading("type", text="Тип тренировки")
        self.tree.heading("duration", text="Длительность")

        self.tree.column("date", width=150)
        self.tree.column("type", width=250)
        self.tree.column("duration", width=150)

        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)

        file_frame = tk.Frame(self.root)
        file_frame.pack(pady=10)

        save_button = tk.Button(
            file_frame,
            text="Сохранить JSON",
            command=self.save_data,
            bg="orange"
        )
        save_button.grid(row=0, column=0, padx=10)

        load_button = tk.Button(
            file_frame,
            text="Загрузить JSON",
            command=self.load_data,
            bg="yellow"
        )
        load_button.grid(row=0, column=1, padx=10)

    def validate_date(self, date_text):
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    def validate_duration(self, duration_text):
        try:
            duration = int(duration_text)
            return duration > 0
        except ValueError:
            return False

    def add_training(self):
        date = self.date_entry.get().strip()
        training_type = self.type_entry.get().strip()
        duration = self.duration_entry.get().strip()

        if not self.validate_date(date):
            messagebox.showerror(
                "Ошибка",
                "Дата должна быть в формате YYYY-MM-DD"
            )
            return

        if not training_type:
            messagebox.showerror(
                "Ошибка",
                "Введите тип тренировки"
            )
            return

        if not self.validate_duration(duration):
            messagebox.showerror(
                "Ошибка",
                "Длительность должна быть положительным числом"
            )
            return

        training = {
            "date": date,
            "type": training_type,
            "duration": int(duration)
        }

        self.trainings.append(training)

        self.refresh_table()
        self.clear_inputs()

        messagebox.showinfo("Успех", "Тренировка добавлена")

    def clear_inputs(self):
        self.date_entry.delete(0, tk.END)
        self.type_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)

    def refresh_table(self, data=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        if data is None:
            data = self.trainings

        for training in data:
            self.tree.insert(
                "",
                tk.END,
                values=(
                    training["date"],
                    training["type"],
                    training["duration"]
                )
            )

    def search_trainings(self):
        type_query = self.search_type.get().strip().lower()
        date_query = self.search_date.get().strip()

        filtered = self.trainings

        if type_query:
            filtered = [
                t for t in filtered
                if type_query in t["type"].lower()
            ]

        if date_query:
            filtered = [
                t for t in filtered
                if date_query == t["date"]
            ]

        self.refresh_table(filtered)

    def save_data(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")]
        )

        if not file_path:
            return

        try:
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(self.trainings, file, ensure_ascii=False, indent=4)

            messagebox.showinfo("Успех", "Данные сохранены")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    def load_data(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json")]
        )

        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                self.trainings = json.load(file)

            self.refresh_table()
            messagebox.showinfo("Успех", "Данные загружены")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    def load_data_auto(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as file:
                    self.trainings = json.load(file)

                self.refresh_table()
            except Exception:
                self.trainings = []

    def on_close(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(self.trainings, file, ensure_ascii=False, indent=4)
        except Exception:
            pass

        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingPlanner(root)

    root.protocol("WM_DELETE_WINDOW", app.on_close)

    root.mainloop()