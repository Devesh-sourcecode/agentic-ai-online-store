import json
from logger import logger
from langchain.tools import tool

# Load orders data
def load_orders():
    with open("data/orders.json", "r") as file:
        return json.load(file)


# Load products data
def load_products():
    with open("data/products.json", "r") as file:
        return json.load(file)


# Tool 1 : Get Order Details
@tool
def get_order(order_id: str):
    """
    Fetch order details using order ID.
    """
    logger.info(f"Calling get_order with {order_id}")

    orders = load_orders()

    for order in orders:
        if order["order_id"] == order_id:
            logger.info(f"Order found: {order_id}")
            return order

    logger.warning(f"Order not found: {order_id}")
    return None


# Tool 2 : Get Product Details
@tool
def get_product(product_id: str):
    """
    Fetch product details using product ID.
    """

    logger.info(f"Calling get_product with {product_id}")

    products = load_products()

    for product in products:
        if product["product_id"] == product_id:
            logger.info(f"Product found: {product_id}")
            return product

    logger.warning(f"Product not found: {product_id}")
    return None


# Tool 3 : Search Products
@tool
def search_products(query: str):
    """
    Search products by keyword or category.
    """

    logger.info(f"Searching products with keyword {query}")

    products = load_products()

    query = query.lower()

    results = [
        product
        for product in products
        if query in product["name"].lower()
        or query in product["category"].lower()
    ]

    logger.info(f"{len(results)} products found")

    return results