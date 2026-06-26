# 🤖 Online Store AI Agent

An Agentic AI-based customer support assistant that answers customer queries related to an online store by selecting the appropriate tools, chaining multiple tool calls when required, and generating customer-friendly responses using Google's Gemini AI.

---

## 📌 Project Overview

This project demonstrates the concept of **Agentic AI**, where an AI agent decides which tool(s) to use based on the customer's question instead of relying only on predefined responses.

The agent can:

- Check order status
- Retrieve product details
- Search products by category
- Suggest cheaper alternatives using multiple tool calls
- Generate natural language responses using Gemini AI

---

## 🚀 Features

- ✅ Order Status Lookup
- ✅ Product Information Retrieval
- ✅ Product Search
- ✅ Cheaper Alternative Recommendation
- ✅ Tool Chaining
- ✅ Customer-Friendly AI Responses
- ✅ Logging
- ✅ Streamlit Web Interface
- ✅ Unit Testing

---

## 🛠️ Tech Stack

|    Technology     |       Purpose          |
|-------------------|------------------------|
| Python 3.12       | Programming Language   |
| Google Gemini API | AI Response Generation |
| Streamlit         | Web Interface          |
| JSON              | Data Storage           |
| Pytest            | Unit Testing           |
| Logging           | Tool Call Logging      |

---

## 📂 Project Structure

```
agentic-ai-store/
│
├── app.py
├── streamlit_app.py
├── agent.py
├── tools.py
├── logger.py
├── requirements.txt
├── README.md
├── design_document.md
│
├── data/
│   ├── orders.json
│   └── products.json
│
├── logs/
│   └── logs.txt
│
├── tests/
│   ├── __init__.py
│   └── test_tools.py
│
└── .env
```

---

## ⚙️ Available Tools

### 1. get_order(order_id)

Returns the order details using the order ID.

Example:

```
get_order("ORD-1002")
```

---

### 2. get_product(product_id)

Returns product information using the product ID.

Example:

```
get_product("P102")
```

---

### 3. search_products(query)

Searches products using keywords or category.

Example:

```
search_products("shoes")
```

---

## 🔄 Tool Chaining

For simple queries, the agent calls a single tool.

Example:

```
Where is order ORD-1002?
```

Flow:

```
User
   ↓
get_order()
   ↓
Gemini Response
```

---

For complex queries, the agent chains multiple tools.

Example:

```
Is there a cheaper alternative to order ORD-1002?
```

Flow:

```
User
   ↓
get_order()
   ↓
get_product()
   ↓
search_products()
   ↓
Compare Prices
   ↓
Gemini Response
```

---

## 💻 Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project:

```bash
cd agentic-ai-store
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file in the project root.

```
GOOGLE_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run the Project

### Terminal Version

```bash
python app.py
```

### Streamlit Web App

```bash
streamlit run streamlit_app.py
```

---

## 🧪 Run Unit Tests

```bash
python -m pytest
```

---

## 💬 Sample Queries

```
Where is order ORD-1002?
```

```
Tell me about product P102
```

```
Show me shoes
```

```
Is there a cheaper alternative to order ORD-1002?
```

---

## ⚠️ Error Handling

The project handles:

- Invalid Order IDs
- Invalid Product IDs
- Empty Search Results
- Invalid User Queries

---

## 🔮 Future Improvements

- Database Integration (MySQL/MongoDB)
- User Authentication
- Order Tracking API
- Shopping Cart Support
- Voice-based AI Assistant
- Multi-language Support

---

## 👨‍💻 Author

**Devesh Saini**

B.Tech CSE (Cyber Security)

Poornima College of Engineering

---

## 📄 License

This project is created for educational and learning purposes.