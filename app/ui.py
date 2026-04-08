import streamlit as st
from app.agent import run_agent

st.set_page_config(page_title="AI Career Agent", layout="centered")

st.title("🤖 AI Career Assistant")

# 🔹 Initialize session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# 🔹 Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 🔹 User input
user_input = st.chat_input("Ask about AI careers...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Get agent response
    with st.spinner("Thinking..."):
        response = run_agent(user_input)

    # Show assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)