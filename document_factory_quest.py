from abc import ABC, abstractmethod

class Document(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

class Report(Document):
    def render(self):
        return "Звіт: демонстраційний документ"

class Invoice(Document):
    def render(self):
        return "Рахунок: демонстраційний документ"

class Contract(Document):
    def render(self):
        return "Договір: демонстраційний документ"

class ShadowReport(Report):
    def render(self):
        return super().render().upper() + " [TEST]"

class ShadowInvoice(Invoice):
    def render(self):
        return f"[TEST] | {super().render()}"

class ShadowContract(Contract):
    def render(self):
        return f"--- TEST ---\n{super().render()}"

ALLOWED_TYPES = {"report", "invoice", "contract"}

class Factory(ABC):
    @abstractmethod
    def create(self, doc_type: str) -> Document:
        pass

class DocumentFactory(Factory):
    def create(self, doc_type: str) -> Document:
        if doc_type not in ALLOWED_TYPES:
            raise ValueError("Тип документа заборонено")
        return {"report": Report, "invoice": Invoice,
                "contract": Contract}[doc_type]()

class ShadowDocumentFactory(Factory):
    def create(self, doc_type: str) -> Document:
        if doc_type not in ALLOWED_TYPES:
            raise ValueError("Тип документа заборонено")
        return {"report": ShadowReport, "invoice": ShadowInvoice,
                "contract": ShadowContract}[doc_type]()

def get_factory(config: dict) -> Factory:
    factories = {"corp": DocumentFactory, "shadow": ShadowDocumentFactory}
    mode = config.get("mode")
    if mode not in factories:
        raise ValueError("Невідомий режим")
    return factories[mode]()

def run(config):
    factory = get_factory(config)
    print(f"Режим: {config['mode']}")
    for doc_type in ("report", "invoice", "contract"):
        print(factory.create(doc_type).render())
    try:
        factory.create("unknown")
    except ValueError as error:
        print(error)

if __name__ == "__main__":
    run({"mode": "corp"})
    run({"mode": "shadow"})
