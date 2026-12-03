from functools import wraps
from decimal import Decimal, InvalidOperation

def parse_transaction(row):
    parts = row.split()
    if len(parts) != 2 or parts[0] not in {"payment", "refund", "transfer"}:
        return None
    try:
        amount = Decimal(parts[1])
        return amount if amount.is_finite() and amount >= 0 else None
    except InvalidOperation:
        return None

def shadow(limit=200):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            total = Decimal(0)
            warned = False
            for row in func(*args, **kwargs):
                amount = parse_transaction(row)
                if amount is None:
                    continue
                total += amount
                if total > limit and not warned:
                    print("Тіньовий ліміт перевищено. Активую схему")
                    warned = True
                yield row
            return total
        return wrapper
    return decorator

def suspicious_counter(threshold=200):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            count = 0
            source = func(*args, **kwargs)
            while True:
                try:
                    row = next(source)
                except StopIteration as end:
                    print(f"Кількість підозрілих транзакцій: {count}")
                    return end.value
                amount = parse_transaction(row)
                if amount is not None and amount > threshold:
                    count += 1
                    print(f"Попередження: транзакція {amount} перевищує поріг {threshold}")
                yield row
        return wrapper
    return decorator

@suspicious_counter(threshold=200)
@shadow(limit=200)
def transactions():
    yield "payment 120"
    yield "refund 50"
    yield "transfer 300"
    yield "invalid"
    yield "payment abc"
    yield "payment 40"

if __name__ == "__main__":
    stream = transactions()
    while True:
        try:
            print(next(stream))
        except StopIteration as end:
            print(f"Фінальна сума: {end.value}")
            break
