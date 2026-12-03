class JunkItem:
    def __init__(self, name: str, quantity: int, value: float):
        self.name = name
        self.quantity = quantity
        self.value = value

    def __repr__(self):
        return f"JunkItem({self.name!r}, {self.quantity}, {self.value})"

class StorageBackend:
    def save(self, items: list[JunkItem]):
        raise NotImplementedError

    def load(self) -> list[JunkItem]:
        raise NotImplementedError

class JunkStorage(StorageBackend):
    def __init__(self, filename: str):
        self.filename = filename

    def serialize(self, items: list[JunkItem], filename: str):
        lines = []
        for item in items:
            if not item.name or any(c in item.name for c in "|\n\r"):
                raise ValueError("Некоректна назва предмета")
            lines.append(f"{item.name}|{item.quantity}|{str(item.value).replace('.', ',')}\n")
        with open(filename, "w", encoding="utf-8") as file:
            file.writelines(lines)

    def parse(self, filename: str) -> list[JunkItem]:
        items = []
        with open(filename, "r", encoding="utf-8") as file:
            for number, line in enumerate(file, 1):
                try:
                    fields = line.rstrip("\r\n").split("|")
                    if len(fields) != 3 or not fields[0].strip():
                        raise ValueError("Некоректний формат")
                    name, quantity, value = fields
                    items.append(JunkItem(name, int(quantity), float(value.replace(",", "."))))
                except ValueError:
                    print(f"Попередження: пропущено рядок {number}")
        return items

    def save(self, items):
        self.serialize(items, self.filename)

    def load(self):
        try:
            return self.parse(self.filename)
        except FileNotFoundError:
            return []

class Warehouse:
    def __init__(self, backend: StorageBackend):
        self.backend = backend

    def add(self, item: JunkItem):
        items = self.backend.load()
        items.append(item)
        self.backend.save(items)

    def get_all(self):
        return self.backend.load()

    def find(self, name: str):
        return [item for item in self.get_all() if item.name.casefold() == name.casefold()]

if __name__ == "__main__":
    original = [
        JunkItem("Бляшанка", 5, 2.5),
        JunkItem("Стара плата", 3, 7.8),
        JunkItem("Купка дротів", 10, 1.2)
    ]
    storage = JunkStorage("junk.txt")
    storage.save(original)
    warehouse = Warehouse(storage)
    restored = warehouse.get_all()
    assert [(i.name, i.quantity, i.value) for i in original] == [
        (i.name, i.quantity, i.value) for i in restored
    ]
    print("Дані відновлено правильно:", restored)
    with open("junk.txt", "a", encoding="utf-8") as file:
        file.write("bad row\nПлата|abc|2,5\nПлата|3|abc\n")
    assert len(warehouse.get_all()) == 3
    warehouse.add(JunkItem("Гвинт", 2, 0.5))
    print("Пошук:", warehouse.find("Гвинт"))
