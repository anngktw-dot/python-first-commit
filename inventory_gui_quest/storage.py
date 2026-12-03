import csv
from pathlib import Path

FIELDS = ("id", "name", "category", "quantity", "price", "location", "created_at")

class CSVStorage:
    def load(self, filename):
        with open(filename, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != list(FIELDS):
                raise ValueError("Некоректні заголовки CSV")
            rows = list(reader)
            if any(None in row or any(v is None for v in row.values()) for row in rows):
                raise ValueError("Некоректна кількість полів")
            return rows

    def save(self, filename, rows):
        path = Path(filename)
        temporary = path.with_name(path.name + ".tmp")
        with temporary.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        temporary.replace(path)
