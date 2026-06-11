import streamlit as st
import os
from dotenv import load_dotenv
from groq_client import get_response

load_dotenv()

st.set_page_config(page_title="AI Chatbot", page_icon="💬", layout="centered")

st.markdown("""
<style>
    .stApp { max-width: 760px; margin: 0 auto; }
    .chat-header { text-align: center; padding: 1.5rem 0 0.5rem; }
    .chat-header h1 { font-size: 1.6rem; font-weight: 600; margin-bottom: 4px; }
    .chat-header p { color: #6b7280; font-size: 0.9rem; }
    .stChatMessage { border-radius: 12px; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_...",
        value=os.getenv("GROQ_API_KEY", ""),
    )
    model_choice = st.selectbox(
        "Model",
        ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768", "gemma2-9b-it"],
        index=0,
    )
    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful, friendly AI assistant. Be concise and clear in your responses.",
        height=120,
    )
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.05)

    st.divider()
    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Built with Streamlit + Groq")

st.markdown("""
<div class="chat-header">
    <h1>💬 AI Chatbot</h1>
    <p>Powered by Groq</p>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Type your message…")

if user_input:
    if not api_key:
        st.error("Please enter your Groq API key in the sidebar.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            try:
                reply = get_response(
                    api_key=api_key,
                    model_name=model_choice,
                    system_prompt=system_prompt,
                    temperature=temperature,
                    messages=st.session_state.messages[:-1],
                    user_input=user_input,
                )
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"Error: {e}")
                st.session_state.messages.pop()