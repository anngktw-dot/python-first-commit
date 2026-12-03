import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime
from uuid import uuid4
from math import isfinite
from storage import CSVStorage, FIELDS

FORM = FIELDS[:-1]
LABELS = ("ID", "Назва", "Категорія", "Кількість", "Ціна", "Розташування", "Створено")

def validate(row, existing):
    errors = {}
    data = {key: str(row[key]).strip() for key in FORM}
    data["id"] = data["id"] or uuid4().hex[:12]
    if data["id"] in existing:
        errors["id"] = "ID вже існує"
    for field in ("name", "category"):
        if not data[field]:
            errors[field] = "Обов'язкове поле"
    try:
        data["quantity"] = int(data["quantity"])
        if data["quantity"] < 0:
            raise ValueError
    except ValueError:
        errors["quantity"] = "Кількість має бути цілим числом >= 0"
    try:
        data["price"] = float(data["price"].replace(",", "."))
        if data["price"] < 0 or not isfinite(data["price"]):
            raise ValueError
    except ValueError:
        errors["price"] = "Ціна має бути числом >= 0"
    return data, errors

class InventoryApp:
    def __init__(self, root, storage):
        self.root, self.storage = root, storage
        self.rows, self.filename, self.selected = {}, None, None
        self.sort_field, self.reverse = "name", False
        root.title("Облік товарів")
        root.geometry("1050x600")
        menu = tk.Menu(root)
        file_menu = tk.Menu(menu, tearoff=False)
        file_menu.add_command(label="Відкрити...", command=self.open_file)
        file_menu.add_command(label="Зберегти", command=self.save)
        file_menu.add_command(label="Зберегти як...", command=lambda: self.save(True))
        menu.add_cascade(label="Файл", menu=file_menu)
        root.config(menu=menu)
        top = ttk.Frame(root, padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Пошук за назвою або категорією:").pack(side="left")
        self.search = tk.StringVar()
        ttk.Entry(top, textvariable=self.search).pack(side="left", fill="x", expand=True, padx=8)
        self.search.trace_add("write", lambda *_: self.refresh())
        body = ttk.Frame(root, padding=10)
        body.pack(fill="both", expand=True)
        table = ttk.Frame(body)
        table.pack(side="left", fill="both", expand=True)
        self.tree = ttk.Treeview(table, columns=FIELDS, show="headings", selectmode="browse")
        for key, label in zip(FIELDS, LABELS):
            self.tree.heading(key, text=label, command=lambda k=key: self.sort(k))
            self.tree.column(key, width=100, minwidth=60)
        scroll = ttk.Scrollbar(table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.select)
        form = ttk.LabelFrame(body, text="Товар", padding=12)
        form.pack(side="right", fill="y", padx=(10, 0))
        self.entries = {}
        for key, label in zip(FORM, LABELS):
            ttk.Label(form, text=label).pack(anchor="w")
            entry = tk.Entry(form, width=23, background="white", foreground="black")
            entry.pack(fill="x", pady=(0, 8))
            self.entries[key] = entry
        for label, command in (("Додати", self.add), ("Оновити", self.update),
                               ("Видалити", self.delete), ("Очистити форму", self.clear)):
            ttk.Button(form, text=label, command=command).pack(fill="x", pady=3)
        self.status = tk.StringVar(value="Готово")
        ttk.Label(root, textvariable=self.status, relief="sunken", padding=5).pack(fill="x", side="bottom")

    def refresh(self):
        query = self.search.get().casefold()
        rows = [r for r in self.rows.values() if query in r["name"].casefold()
                or query in r["category"].casefold()]
        field = self.sort_field
        rows.sort(key=lambda r: r[field] if field in ("quantity", "price")
                  else str(r[field]).casefold(), reverse=self.reverse)
        self.tree.delete(*self.tree.get_children())
        for row in rows:
            self.tree.insert("", "end", iid=row["id"], values=[row[k] for k in FIELDS])
        if self.selected and self.tree.exists(self.selected):
            self.tree.selection_set(self.selected)
        elif self.selected:
            self.clear()

    def sort(self, field):
        self.reverse = not self.reverse if self.sort_field == field else False
        self.sort_field = field
        self.refresh()

    def clear(self):
        self.selected = None
        self.tree.selection_remove(*self.tree.selection())
        for entry in self.entries.values():
            entry.delete(0, "end")
            entry.configure(background="white")
        self.status.set("Форму очищено")

    def select(self, event=None):
        ids = self.tree.selection()
        if not ids:
            return
        self.selected = ids[0]
        for key, entry in self.entries.items():
            entry.delete(0, "end")
            entry.insert(0, str(self.rows[self.selected][key]))
            entry.configure(background="white")

    def read_form(self, exclude=None):
        existing = set(self.rows) - ({exclude} if exclude else set())
        data, errors = validate({k: e.get() for k, e in self.entries.items()}, existing)
        for key, entry in self.entries.items():
            entry.configure(background="#ffd6d6" if key in errors else "white")
        if errors:
            self.status.set("; ".join(errors.values()))
            return None
        return data

    def add(self):
        data = self.read_form()
        if data is not None:
            data["created_at"] = datetime.now().isoformat(timespec="seconds")
            self.rows[data["id"]] = data
            self.clear()
            self.refresh()
            self.status.set("Товар додано")

    def update(self):
        old = self.selected
        if old not in self.rows:
            self.status.set("Оберіть товар")
            return
        data = self.read_form(old)
        if data is not None:
            data["created_at"] = self.rows[old]["created_at"]
            del self.rows[old]
            self.rows[data["id"]] = data
            self.selected = data["id"]
            self.refresh()
            self.status.set("Товар оновлено")

    def delete(self):
        if self.selected not in self.rows:
            self.status.set("Оберіть товар")
            return
        if messagebox.askyesno("Видалення", "Видалити обраний товар?"):
            del self.rows[self.selected]
            self.clear()
            self.refresh()
            self.status.set("Товар видалено")

    def open_file(self):
        filename = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if not filename:
            return
        try:
            loaded = {}
            for row in self.storage.load(filename):
                if not row["id"].strip():
                    raise ValueError("Порожній ID у файлі")
                data, errors = validate(row, loaded)
                if errors:
                    raise ValueError("; ".join(errors.values()))
                data["created_at"] = row["created_at"]
                datetime.fromisoformat(data["created_at"])
                loaded[data["id"]] = data
            self.rows, self.filename = loaded, filename
            self.clear()
            self.refresh()
            self.status.set("Дані завантажено")
        except (OSError, ValueError, UnicodeError) as error:
            messagebox.showerror("Помилка", str(error))
            self.status.set("Не вдалося відкрити файл")

    def save(self, save_as=False):
        filename = self.filename
        if save_as or not filename:
            filename = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if not filename:
            return
        try:
            self.storage.save(filename, list(self.rows.values()))
            self.filename = filename
            self.status.set("Усі товари збережено")
        except (OSError, ValueError) as error:
            messagebox.showerror("Помилка", str(error))

if __name__ == "__main__":
    root = tk.Tk()
    InventoryApp(root, CSVStorage())
    root.mainloop()
