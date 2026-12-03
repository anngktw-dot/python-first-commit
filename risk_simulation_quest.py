"""Навчальна симуляція конкурентного доступу до умовних запасів.
Інваріанти: залишок >= 0; початковий запас = залишок + видано;
загальна вартість = сума виданих одиниць за ціною кожного складу.
"""
import random
import threading
import time
from contextlib import nullcontext

class Warehouse:
    def __init__(self, name, meds, price_per_unit):
        self.name = name
        self.initial = self.meds = meds
        self.price_per_unit = price_per_unit
        self.lock = threading.Lock()

    def steal(self, amount, unsafe=False):
        outcome = random.choice(("success", "partial", "caught"))
        if outcome == "caught":
            return 0
        if outcome == "partial":
            amount = random.randint(0, amount)
        taken = min(amount, max(0, self.meds))
        if unsafe:
            time.sleep(0.001)
        self.meds -= taken
        return taken

class Runner(threading.Thread):
    def __init__(self, warehouse, name, locked=True, fast=False):
        super().__init__(name=name)
        self.warehouse = warehouse
        self.locked = locked
        self.fast = fast
        self.stolen = self.profit = self.progress = 0

    def run(self):
        for _ in range(10):
            amount = random.randint(10, 30)
            with self.warehouse.lock if self.locked else nullcontext():
                taken = self.warehouse.steal(amount, not self.locked)
                self.stolen += taken
                self.profit += taken * self.warehouse.price_per_unit
            self.progress += 1
            if not self.fast:
                time.sleep(random.uniform(0.1, 0.5))

def simulate(locked=True, fast=False):
    warehouses = [Warehouse(f"Склад {i+1}", random.randint(100, 300), 10)
                  for i in range(3)]
    runners = [Runner(warehouses[i % 3], f"Runner {i+1}", locked, fast)
               for i in range(5)]
    for runner in runners:
        runner.start()
    if not fast:
        while any(r.is_alive() for r in runners):
            print(" | ".join(f"{r.name}: [{'#'*r.progress}{'-'*(10-r.progress)}]"
                             for r in runners))
            time.sleep(0.1)
    for runner in runners:
        runner.join()
    profit = sum(r.profit for r in runners)
    for w in warehouses:
        stolen = sum(r.stolen for r in runners if r.warehouse is w)
        assert w.meds >= 0, f"{w.name}: від'ємний залишок {w.meds}"
        assert w.initial == w.meds + stolen, f"{w.name}: порушення балансу"
        if not fast:
            print(f"{w.name}: було {w.initial}, залишилось {w.meds}, видано {stolen}")
    assert profit == sum(r.stolen * r.warehouse.price_per_unit for r in runners), "Помилка вартості"
    if not fast:
        print("Загальна вартість:", profit)

def experiment():
    for i in range(100):
        simulate(locked=True, fast=True)
    print("З Lock: 100 перевірок пройдено")
    failures = 0
    for i in range(1, 101):
        try:
            simulate(locked=False, fast=True)
        except AssertionError as error:
            failures += 1
            if failures == 1:
                print(f"Без Lock, перший збій на прогоні {i}: {error}")
    print(f"Без Lock: {failures} збоїв зі 100")
    if not failures:
        print("Цього разу гонка не проявилася; результат залежить від планувальника.")

if __name__ == "__main__":
    simulate()
    experiment()
