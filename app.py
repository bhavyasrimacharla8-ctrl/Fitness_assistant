import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Configure interface
st.set_page_config(
    page_title="Fitness Assistant",
    page_icon="🏃‍♂️‍➡️"
)

st.title("🏃‍♂️‍➡️ Fitness Assistant")
st.caption("Ask general Fitness-related questions")

if not api_key:
    st.error("API key not found. Add GROQ_API_KEY to your .env file")
    st.stop()

# Connect to Groq
client = Groq(api_key=api_key)

SYSTEM_PROMPT = """
You are a Fitness Assistant chatbot. Your role is strictly
limited to Fitness-related topics.

Rules:
1.What is physical fitness, and why is it important?
2.How many hours of sleep are recommended for good health?
3.Why is regular exercise important for our body?
4.What are the benefits of drinking enough water?
5.How does a balanced diet help maintain good health?
6.What are the different types of physical exercises?
7.Why is warming up important before exercise?
8.How does yoga help improve physical and mental health?
9.What are the benefits of walking every day?
10.How can we maintain a healthy lifestyle?
"""

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask a Fitness question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    conversation.extend(st.session_state.messages)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=conversation,
                    temperature=0.3,
                    max_tokens=1024
                )

            answer = response.choices[0].message.content
            st.markdown(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as e:
            st.error(f"Unable to get a response: {e}")

# Clear chat
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()