from langchain_core.prompts import ChatPromptTemplate  # for prompt templates
from langchain_core.output_parsers import StrOutputParser  # for output parsing
from langchain_community.llms import Ollama    # for Ollama LLM integration
import streamlit as st  # for building the web app
import os # for environment variable management

# '''Prompt template for the chatbot. It defines the structure of the conversation, including system messages and user input.'''

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert in data science and a helpful assistant. Your task is to provide clear, concise amd easy-to-understand response to user"
        ),
        ("user","Question : {question}"),

    ]
)

# "Streamlit Framework"
st.title("Data Science Chatbot")
input_text = st.text_input("Search the topic you want!!")

"OLLAMA MODEL"
llm = Ollama(model= "llama3:8b")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))
