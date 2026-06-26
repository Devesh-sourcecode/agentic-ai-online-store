import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from tools import get_order, get_product, search_products


def test_get_order():

    order = get_order.invoke("ORD-1002")

    assert order["status"] == "Delivered"


def test_get_product():

    product = get_product.invoke("P102")

    assert product["name"] == "Adidas Shoes"


def test_search_products():

    products = search_products.invoke("shoes")

    assert len(products) >= 1