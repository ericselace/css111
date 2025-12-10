from  selace import load_inventory,record_sale
import csv
import math
import pytest
def test_load_inventory():
    inventory = load_inventory()

    
    assert inventory, "Inventory should not be empty"
    assert "P001" in inventory, "Product ID 'P001' should be in the inventory"
    product = inventory["P001"]
    assert product["name"] == "Milk", f"Expected name 'Milk', got '{product['name']}'"
    assert math.isclose(product["price"], 2.5, abs_tol=0.01), f"Expected price ~2.5, got {product['price']}"
    assert product["stock"] == 100, f"Expected stock 100, got {product['stock']}"

pytest.main(["-v", "--tb=line", "-rN", __file__])