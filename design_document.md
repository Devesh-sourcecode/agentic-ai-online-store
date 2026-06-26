# Agentic AI Assignment - Design Document

## 1. Project Title

**Online Store AI Agent using Gemini AI**

---

## 2. Problem Statement

Online stores receive a large number of customer queries regarding order status, product information, product searches, and purchase recommendations. Handling these queries manually can be time-consuming and inefficient.

The objective of this project is to build an AI agent capable of understanding customer questions, selecting the appropriate tool(s), executing them in the correct order, and generating clear, customer-friendly responses.

---

## 3. Objective

The primary objective of this project is to demonstrate the concept of **Agentic AI** by building an intelligent customer support assistant that can:

* Understand customer questions.
* Select the correct tool based on the query.
* Chain multiple tool calls when necessary.
* Generate natural language responses using Google's Gemini AI.
* Handle invalid inputs gracefully.

---

## 4. System Architecture

```
                User
                  │
                  ▼
           run_agent()
                  │
      ┌───────────┼───────────┐
      ▼           ▼           ▼
 Order Query  Product Query  Search Query
      │           │           │
      ▼           ▼           ▼
 get_order() get_product() search_products()
      │           │           │
      └───────┬───┴───────────┘
              ▼
     Tool Chaining (if required)
              ▼
        Gemini AI Response
              ▼
         Customer Response
```

---

## 5. Available Tools

### 1. get_order(order_id)

Retrieves order details using the provided order ID.

Returns:

* Order ID
* Product ID
* Order Status

---

### 2. get_product(product_id)

Retrieves product details using the product ID.

Returns:

* Product Name
* Product Category
* Product Price

---

### 3. search_products(query)

Searches products by category or keyword.

Returns a list of matching products.

---

## 6. Tool Chaining

One of the main features of this project is **tool chaining**.

Example Query:

```
Is there a cheaper alternative to order ORD-1002?
```

Execution Flow:

```
get_order()
        ↓
get_product()
        ↓
search_products()
        ↓
Compare Product Prices
        ↓
Generate AI Response
```

This demonstrates the agent's ability to execute multiple tools sequentially before generating a response.

---

## 7. Technologies Used

* Python 3.12
* Google Gemini API
* Streamlit
* JSON Database
* Pytest
* Logging Module

---

## 8. Error Handling

The system handles multiple error scenarios, including:

* Invalid Order IDs
* Invalid Product IDs
* Empty Search Results
* Unsupported User Queries

Instead of returning raw errors, the agent generates user-friendly messages.

---

## 9. Design Decisions

Several design decisions were made while developing this project:

* JSON files were used instead of a database to keep the project lightweight.
* Individual functions were implemented as reusable tools.
* Gemini AI was used to generate customer-friendly responses.
* Streamlit was selected for the user interface because it allows rapid development with minimal code.
* Logging was added to record tool execution for debugging and monitoring.

---

## 10. Project Workflow

```
Customer Question
        │
        ▼
Analyze Query
        │
        ▼
Select Tool(s)
        │
        ▼
Execute Tool(s)
        │
        ▼
Collect Data
        │
        ▼
Generate AI Response
        │
        ▼
Display Result
```

---

## 11. Future Improvements

The following enhancements can be added in future versions:

* Database integration (MySQL/MongoDB)
* Real-time order tracking API
* User authentication
* Voice-enabled AI assistant
* Multi-language support
* Deployment on cloud platforms

---

## 12. Conclusion

This project successfully demonstrates the core concepts of Agentic AI. The AI agent can understand customer requests, select the appropriate tools, chain multiple tool calls when required, and generate natural language responses. The implementation is lightweight, modular, and can be extended further for real-world customer support applications.
