from langchain_community.llms import Ollama
import streamlit as st
from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "you are a helpful assistant. please respond to the asked questions"),
        ("user", "Q: {question}")
    ]
)

# Streamlit
st.title("My Chat gpt")
input_text = st.text_input("what question do you have ")


# SetUp local LLM

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    huggingfacehub_api_token=st.secrets["HF_TOKEN"],
)
output_parser = StrOutputParser()


# Chaining the entire thing
chain = prompt | llm | output_parser


# Validation based input
if input_text:
    st.write(chain.invoke({"question": input_text}))
