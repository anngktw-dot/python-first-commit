from models import Medicine, Antibiotic, Vitamin, Vaccine

def print_medicines(items: list[Medicine]):
    for item in items:
        print(item.info())

if __name__ == "__main__":
    medicines = [
        Antibiotic("Антибіотик A", 5, 120.0),
        Vitamin("Вітамін B", 10, 50.0),
        Vaccine("Вакцина C", 3, 200.0),
    ]
    print_medicines(medicines)
    assert abs(medicines[2].total_price() - 660.0) < 0.000001
    # Умови зберігання наведені за умовою навчального завдання.
