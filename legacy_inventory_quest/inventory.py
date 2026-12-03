from dataclasses import dataclass, field
from datetime import date
import csv

@dataclass(order=True)
class Item:
    category: str
    value: float
    name: str = field(compare=False)
    quantity: int = field(compare=False)
    condition: str = field(compare=False)
    location: str = field(compare=False)
    added_at: str = field(default_factory=lambda: date.today().isoformat(), compare=False)

    def total_value(self):
        return self.quantity * self.value * {"зламаний": 0.2, "уживаний": 0.7}.get(self.condition, 1.0)

@dataclass
class Inventory:
    items: list[Item] = field(default_factory=list)

    def add_item(self, item):
        if any(i.name == item.name for i in self.items):
            raise ValueError("Дублікат назви")
        self.items.append(item)

    def remove_item(self, name):
        for item in self.items:
            if item.name == name:
                self.items.remove(item)
                return item
        raise KeyError(name)

    def find_by_category(self, category):
        return self.filter_items(category=category)

    def total_inventory_value(self):
        return sum(i.total_value() for i in self.items)

    def filter_items(self, **fields):
        if not set(fields).issubset(Item.__dataclass_fields__):
            raise ValueError("Невідоме поле")
        return [i for i in self.items if all(getattr(i, k) == v for k, v in fields.items())]

    def sorted_items(self):
        return sorted(self.items)

    def export_summary(self):
        result = {}
        for item in self.items:
            result[item.category] = result.get(item.category, 0) + item.quantity
        return result

    def save_to_csv(self, filename):
        with open(filename, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter=";")
            for i in self.items:
                writer.writerow([i.name, i.category, i.quantity, i.value, i.condition, i.location, i.added_at])

    @classmethod
    def load_from_csv(cls, filename):
        inventory = cls()
        with open(filename, encoding="utf-8", newline="") as f:
            for row in csv.reader(f, delimiter=";"):
                if len(row) not in (6, 7):
                    raise ValueError("Некоректний рядок")
                n, c, q, v, s, loc = row[:6]
                extra = {"added_at": row[6]} if len(row) == 7 else {}
                inventory.add_item(Item(c, float(v), n, int(q), s, loc, **extra))
        return inventory

def load(filename):
    return Inventory.load_from_csv(filename)

def zvit(filename):
    inventory = load(filename)
    print("Барахла:", len(inventory.items))
    for i in sorted(inventory.items, key=lambda x: x.location):
        print(i.location, "|", i.name, "|", i.quantity, "шт |", round(i.total_value(), 2))
    print("Разом:", round(inventory.total_inventory_value(), 2))

if __name__ == "__main__":
    zvit("barakhlo.csv")
