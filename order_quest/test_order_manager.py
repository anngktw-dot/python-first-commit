import pytest
from service_body_test import Order

@pytest.mark.parametrize('items,expected', [([],0), ([{'price': 5,'quantity': 2}],10), ([{'price': 2.5,'quantity': 4},{'price': 3,'quantity': 0},{'price': 7,'quantity': 2}],24)])
def test_total(items, expected):
    assert Order(1, items).total() == pytest.approx(expected)

def test_most_expensive():
    items = [{'price': 5,'quantity': 100},{'price': 10,'quantity': 1}]
    assert Order(1, items).most_expensive() is items[1]

def test_most_expensive_empty():
    with pytest.raises(ValueError):
        Order(1, []).most_expensive()

def test_most_expensive_tie():
    items = [{'price': 5,'quantity': 1},{'price': 5,'quantity': 2}]
    assert Order(1, items).most_expensive() is items[0]

@pytest.mark.parametrize('percent', [0, 25, 100])
def test_discount(percent):
    items = [{'price': 80,'quantity': 2},{'price': 20,'quantity': 3}]
    order = Order(1, items)
    order.apply_discount(percent)
    assert [i['price'] for i in items] == pytest.approx([80*(1-percent/100),20*(1-percent/100)])
    assert [i['quantity'] for i in items] == [2,3]
    assert order.total() == pytest.approx(220*(1-percent/100))

@pytest.mark.parametrize('percent', [-1, 101])
def test_invalid_discount(percent):
    items = [{'price': 80,'quantity': 2}]
    with pytest.raises(ValueError, match='Invalid discount'):
        Order(1, items).apply_discount(percent)
    assert items[0]['price'] == 80

def test_empty_discount():
    order = Order(1, [])
    order.apply_discount(50)
    assert order.items == []

@pytest.mark.parametrize('items,expected', [([], '<Order 42: 0 items>'), ([{'price':1,'quantity':1}], '<Order 42: 1 items>')])
def test_repr(items, expected):
    assert repr(Order(42, items)) == expected
