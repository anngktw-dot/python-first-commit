from abc import ABC, abstractmethod

class Transport(ABC):
    def __init__(self, name: str, speed: int, capacity: int):
        self.name = name
        self.speed = speed
        self.capacity = capacity

    @abstractmethod
    def move(self, distance: float) -> float:
        pass

    @abstractmethod
    def fuel_consumption(self, distance: float) -> float:
        pass

    @abstractmethod
    def info(self) -> str:
        pass

    def calculate_cost(self, distance, price_per_unit):
        return self.fuel_consumption(distance) * price_per_unit

class Car(Transport):
    def move(self, distance):
        return distance / self.speed

    def fuel_consumption(self, distance):
        return distance * 0.07

    def info(self):
        return f"Автомобіль: {self.name}"

class Bus(Transport):
    def __init__(self, name, speed, capacity, passengers):
        super().__init__(name, speed, capacity)
        self.passengers = passengers

    def move(self, distance):
        if self.passengers > self.capacity:
            print("Перевантажено!")
        return distance / self.speed

    def fuel_consumption(self, distance):
        return distance * 0.15

    def info(self):
        return f"Автобус: {self.name}"

class Bicycle(Transport):
    def __init__(self, name, speed, capacity):
        super().__init__(name, min(speed, 20), capacity)

    def move(self, distance):
        return distance / self.speed

    def fuel_consumption(self, distance):
        return 0.0

    def info(self):
        return f"Велосипед: {self.name}"

class ElectricCar(Car):
    def battery_usage(self, distance):
        return distance * 0.2

    def fuel_consumption(self, distance):
        return 0.0

    def calculate_cost(self, distance, price_per_unit):
        return self.battery_usage(distance) * price_per_unit

    def info(self):
        return f"Електромобіль: {self.name}"

if __name__ == "__main__":
    transports = [
        Car("BMW", 100, 5),
        Bus("Mercedes", 80, 40, 45),
        Bicycle("Giant", 25, 1),
        ElectricCar("Tesla", 120, 5)
    ]
    for transport in transports:
        print(transport.info())
        print(f"Час у дорозі: {transport.move(100):.2f} год")
        print(f"Витрати пального: {transport.fuel_consumption(100):.2f} л")
        if isinstance(transport, ElectricCar):
            print(f"Енергія: {transport.battery_usage(100):.2f} кВт·год")
            print(f"Вартість: {transport.calculate_cost(100, 5):.2f} грн")
        else:
            print(f"Вартість: {transport.calculate_cost(100, 60):.2f} грн")
        print("-" * 40)
