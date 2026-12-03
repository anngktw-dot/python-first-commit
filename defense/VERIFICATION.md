# Фактична перевірка — 3 грудня 2026 року

Python 3.11.14; Tkinter перевірено Python 3.13.7. Тести й демонстрації виконувалися в окремих копіях.

| Перевірка | Код завершення |
|---|---:|
| [tests-document-factory-shadow](evidence/tests-document-factory-shadow.log) | 0 |
| [tests-transport-oop](evidence/tests-transport-oop.log) | 0 |
| [tests-legacy_inventory_quest](evidence/tests-legacy_inventory_quest.log) | 0 |
| [tests-order_quest](evidence/tests-order_quest.log) | 0 |
| [tests-network_quest](evidence/tests-network_quest.log) | 0 |
| [tests-calculators](evidence/tests-calculators.log) | 0 |
| [demo-advanced_calculator](evidence/demo-advanced_calculator.log) | 0 |
| [demo-client_sorting](evidence/demo-client_sorting.log) | 0 |
| [demo-decorators_quest](evidence/demo-decorators_quest.log) | 0 |
| [demo-document_factory_quest](evidence/demo-document_factory_quest.log) | 0 |
| [demo-junk_storage_quest](evidence/demo-junk_storage_quest.log) | 0 |
| [demo-main](evidence/demo-main.log) | 0 |
| [demo-medicine_batch](evidence/demo-medicine_batch.log) | 0 |
| [demo-risk_simulation_quest](evidence/demo-risk_simulation_quest.log) | 0 |
| [demo-transport_quest](evidence/demo-transport_quest.log) | 0 |
| [demo-chronology-quest-main](evidence/demo-chronology-quest-main.log) | 0 |
| [demo-document-factory-shadow-main](evidence/demo-document-factory-shadow-main.log) | 0 |
| [demo-transport-oop-main](evidence/demo-transport-oop-main.log) | 0 |
| [demo-legacy_inventory_quest-inventory](evidence/demo-legacy_inventory_quest-inventory.log) | 0 |
| [demo-legacy_inventory_quest-blocknot](evidence/demo-legacy_inventory_quest-blocknot.log) | 0 |
| [demo-medicine-structure-main](evidence/demo-medicine-structure-main.log) | 0 |
| [demo-medicine_quest-main](evidence/demo-medicine_quest-main.log) | 0 |
| [demo-supply_analysis_quest-analysis](evidence/demo-supply_analysis_quest-analysis.log) | 0 |
| [invalid-calculator](evidence/invalid-calculator.log) | 0 |
| [tk-startup](evidence/tk-startup.log) | 0 |
| [gui-tk](evidence/gui-tk.log) | 0 |

Логи є фактичним виводом запусків. Код 0 для демонстрації означає успішне завершення; він не є доказом повного покриття всіх сценаріїв.

Обмеження даних: legacy_inventory_quest/barakhlo.csv демонстраційний; supplies.csv відновлено зі скриншота. Оригінальні набори та умови завдань для повної звірки відсутні. Пошкоджені рядки хронології залишено видимими у звіті.

artifacts/inventory_gui_quest/demo_inventory.csv створено спеціально для демонстрації GUI; це не оригінальні дані завдання.

Виправлено аварійне завершення базового калькулятора на нечисловому вводі; додано 12 тестів калькуляторів.
