import streamlit as st
from huggingface_hub import InferenceClient

st.title("HF Test")

client = InferenceClient(
    token=st.secrets["HF_TOKEN"]
)

if st.button("Test"):
    response = client.chat_completion(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=[
            {"role": "user", "content": "Say hello in one sentence."}
        ],
        max_tokens=50,
    )

    st.write(response.choices[0].message.content)