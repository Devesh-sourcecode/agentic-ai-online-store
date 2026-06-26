import streamlit as st
from agent import run_agent

st.set_page_config(
    page_title="Online Store AI Agent",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Online Store AI Agent")

st.markdown("""
Ask questions like:

- 📦 Where is order ORD-1002?
- 👟 Show me shoes
- 💰 Is there a cheaper alternative to order ORD-1002?
- 📱 Tell me about product P102
""")

question = st.text_input("Enter your question")

if st.button("Ask Agent"):

    if not question.strip():
        st.warning("Please enter a question.")
    else:

        with st.spinner("Thinking..."):
            answer = run_agent(question)

        st.success("Response")
        st.markdown(answer)