import os
import re

from dotenv import load_dotenv
import google.generativeai as genai

from tools import get_order, get_product, search_products

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def detect_intent(question: str):

        prompt = f"""
        You are an AI assistant for an online store.

        Classify the customer's request into ONE of these intents:

        1. ORDER_STATUS
        2. PRODUCT_INFO
        3. PRODUCT_SEARCH
        4. CHEAPER_ALTERNATIVE
        5. UNKNOWN

        Only return the intent name.

        Customer Question:
        {question}
        """

        response = model.generate_content(prompt)

        return response.text.strip()

def cheaper_alternative(order_id: str):

    # Tool 1
    order = get_order.invoke(order_id)

    if not order:
        return None

    # Tool 2
    product = get_product.invoke(order["product_id"])

    if not product:
        return None

    # Tool 3
    products = search_products.invoke(product["category"])

    cheaper_products = []

    for p in products:

        if (
            p["product_id"] != product["product_id"]
            and p["price"] < product["price"]
        ):
            cheaper_products.append(p)

    if len(cheaper_products) == 0:
        return {
            "current_product": product,
            "alternative": None
        }

    cheapest = min(
        cheaper_products,
        key=lambda x: x["price"]
    )

    return {
        "current_product": product,
        "alternative": cheapest
    }

def run_agent(question: str):

    question_lower = question.lower()

    # ==========================
    # CHEAPER ALTERNATIVE
    # ==========================

    if "cheaper" in question_lower or "alternative" in question_lower:

        match = re.search(r"ord-\d+", question_lower)

        if not match:
            return "Please provide a valid order ID."

        order_id = match.group().upper()

        result = cheaper_alternative(order_id)

        if result is None:
            return f"Sorry, I couldn't find order {order_id}."

        current = result["current_product"]
        alternative = result["alternative"]

        if alternative is None:
            return (
                f"Your current product is {current['name']} "
                f"(₹{current['price']}).\n\n"
                "There is no cheaper alternative available."
            )

        savings = current["price"] - alternative["price"]

        prompt = f"""
        You are an AI shopping assistant.

        Customer Question:
        {question}

        Current Product:
        {current}

        Cheaper Alternative:
        {alternative}

        Money Saved:
        ₹{savings}

        Generate a professional response using exactly this structure.

        💰 Cheaper Alternative Found

        Current Product:
        - Name:
        - Price:

        Suggested Product:
        - Name:
        - Price:

        Savings:
        - ₹

        Recommendation:
        One short sentence explaining why the alternative is a good option.

        Do not use greetings.
        Do not add unnecessary text.
        """

        response = model.generate_content(prompt)

        return response.text

    # ==========================
    # ORDER QUERY
    # ==========================

    if "order" in question_lower:

        match = re.search(r"ord-\d+", question_lower)

        if match:

            order_id = match.group().upper()

            order = get_order.invoke(order_id)

            if not order:
                return f"Sorry, I couldn't find order {order_id}."

            prompt = f"""
            You are a customer support assistant for an online store.

            Customer Question:
            {question}

            Order Details:
            {order}

            Respond in this format:

            📦 Order Status

            • Order ID:
            • Product ID:
            • Current Status:

            End with one short helpful sentence.

            Do not use greetings like "Hello" or "Hi".
            Keep the response professional and concise.
            """

            response = model.generate_content(prompt)

            return response.text

    # ==========================
    # PRODUCT QUERY
    # ==========================

    if "product" in question_lower:

        match = re.search(r"p\d+", question_lower)

        if match:

            product_id = match.group().upper()

            product = get_product.invoke(product_id)

            if not product:
                return f"Sorry, product {product_id} was not found."

            prompt = f"""
            You are a customer support assistant.

            Customer Question:
            {question}

            Product Details:
            {product}

            Respond in this format:

            📦 Product Information

            • Product Name:
            • Product ID:
            • Category:
            • Price:

            Keep the response professional.

            Do not add greetings.
            """

            response = model.generate_content(prompt)

            return response.text

    # ==========================
    # SEARCH PRODUCTS
    # ==========================

    search_keyword = None

    if "shoe" in question_lower:
        search_keyword = "shoes"

    elif "laptop" in question_lower:
        search_keyword = "laptop"

    elif "headphone" in question_lower:
        search_keyword = "headphones"

    if search_keyword:

        products = search_products.invoke(search_keyword)

        if products:

            prompt = f"""
            You are a shopping assistant.

            Customer Question:
            {question}

            Matching Products:
            {products}

            Show all matching products.

            For each product include:

            • Product Name
            • Product ID
            • Price

            Keep it short.

            Do not use greetings.
            """

            response = model.generate_content(prompt)

            return response.text

    return "Sorry, I couldn't understand your request."