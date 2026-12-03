from pathlib import Path
import pytest
import blocknot
from inventory import load, zvit

ROOT = Path(__file__).parent
DATA = ROOT / "barakhlo.csv"
GOLDEN = (ROOT / "golden.txt").read_text(encoding="utf-8")

def test_legacy_golden(capsys):
    blocknot.rich.clear()
    blocknot.zvit(DATA)
    assert capsys.readouterr().out == GOLDEN

def test_refactored_golden_twice(capsys):
    for _ in range(2):
        zvit(DATA)
        assert capsys.readouterr().out == GOLDEN

def test_roundtrip(tmp_path):
    original = load(DATA)
    path = tmp_path / "saved.csv"
    original.save_to_csv(path)
    restored = load(path)
    assert [vars(i) for i in original.items] == [vars(i) for i in restored.items]

def test_duplicate():
    inventory = load(DATA)
    with pytest.raises(ValueError):
        inventory.add_item(inventory.items[0])

def test_sort_filter_summary():
    inventory = load(DATA)
    ordered = inventory.sorted_items()
    assert [(i.category, i.value) for i in ordered] == sorted((i.category, i.value) for i in inventory.items)
    assert sum(inventory.export_summary().values()) == sum(i.quantity for i in inventory.items)
    assert all(i.category == "інструменти" for i in inventory.find_by_category("інструменти"))
