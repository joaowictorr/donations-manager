from src.inventory import InventoryManager
import pytest

def test_add_item():
    inv = InventoryManager()
    assert inv.add_item("Arroz", 10) == 10

def test_remove_item_error():
    inv = InventoryManager()
    with pytest.raises(ValueError):
        inv.remove_item("Água", 5)