import streamlit as st
from huggingface_hub import InferenceClient

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="My ChatGPT",
    page_icon="🤖",
)

st.title("🤖 My ChatGPT")

# -----------------------------
# Hugging Face Client
# -----------------------------
client = InferenceClient(
    token=st.secrets["HF_TOKEN"]
)

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ]

# Display previous messages
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# -----------------------------
# Chat Input
# -----------------------------
if prompt := st.chat_input("Ask me anything..."):

    # Show user message
    st.chat_message("user").markdown(prompt)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Generate response
    response = client.chat_completion(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=st.session_state.messages,
        max_tokens=512,
        temperature=0.7,
    )

    answer = response.choices[0].message.content

    # Show assistant message
    with st.chat_message("assistant"):
        st.markdown(answer)

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )