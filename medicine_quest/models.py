from abc import ABC, abstractmethod
from math import isfinite

class Medicine(ABC):
    def __init__(self, name: str, quantity: int, price: float):
        if not isinstance(name, str) or type(quantity) is not int or type(price) is not float:
            raise TypeError("Очікуються str, int, float")
        if not name.strip() or quantity < 0 or price < 0 or not isfinite(price):
            raise ValueError("Некоректні дані")
        self.name = name
        self.quantity = quantity
        self.price = price

    @abstractmethod
    def requires_prescription(self) -> bool:
        pass

    @abstractmethod
    def storage_requirements(self) -> str:
        pass

    def total_price(self) -> float:
        return self.quantity * self.price

    @abstractmethod
    def info(self) -> str:
        return (f"{self.name}: кількість {self.quantity}, "
                f"ціна {self.price:.2f}, загалом {self.total_price():.2f}, "
                f"рецепт: {self.requires_prescription()}, "
                f"зберігання: {self.storage_requirements()}")

class Antibiotic(Medicine):
    def requires_prescription(self) -> bool:
        return True

    def storage_requirements(self) -> str:
        return "8–15°C, темне місце"

    def info(self) -> str:
        return "Антибіотик | " + super().info()

class Vitamin(Medicine):
    def requires_prescription(self) -> bool:
        return False

    def storage_requirements(self) -> str:
        return "15–25°C, сухо"

    def info(self) -> str:
        return "Вітамін | " + super().info()

class Vaccine(Medicine):
    def requires_prescription(self) -> bool:
        return True

    def storage_requirements(self) -> str:
        return "2–8°C, холодильник"

    def total_price(self) -> float:
        return super().total_price() * 1.10

    def info(self) -> str:
        return "Вакцина | " + super().info()
