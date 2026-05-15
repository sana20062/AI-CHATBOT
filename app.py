
import streamlit as st
import requests
from datetime import datetime

# Page settings
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #141e30, #243b55);
    color: white;
}

h1 {
    color: #00ffd5 !important;
    text-align: center;
}

.stChatMessage {
    border-radius: 15px;
    padding: 10px;
    margin-bottom: 10px;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.stButton>button {
    background-color: #00c2ff;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px;
}

.stButton>button:hover {
    background-color: #0099cc;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("⚙️ AI Settings")

    model = st.selectbox(
        "Choose AI Model",
        ["llama3", "phi3"]
    )

    theme = st.selectbox(
        "Theme",
        ["Blue", "Dark"]
    )

    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.success("✅ AI Connected")

    st.info("Made using Python + Streamlit + Ollama")

# Main title
st.title("🤖 Advanced AI Assistant")
st.caption("Smart Local AI Chatbot")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "time" in message:
            st.caption(message["time"])

# Chat input
from datetime import datetime

current_time = datetime.now().strftime("%I:%M:%S %p")

st.sidebar.markdown("## 🕒 Current Time")
st.sidebar.write(current_time)
prompt = st.chat_input("Ask me anything...")

if prompt:

    current_time = datetime.now().strftime("%I:%M %p")

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt,
        "time": current_time
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
        st.caption(current_time)

    # Assistant response
    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": model,
                        "prompt": prompt,
                        "stream": False
                    }
                )

                data = response.json()
                answer = data["response"]

                st.markdown(answer)
                st.caption(current_time)

                # Save AI response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "time": current_time
                })

            except Exception as e:
                 st.error(f"Error: {e}")