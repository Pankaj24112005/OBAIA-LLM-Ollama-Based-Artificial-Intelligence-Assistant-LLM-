import streamlit as st  # for building the web app

from langchain_community.llms import Ollama    # for Ollama LLM integration

# Initialize our model

ollama = Ollama(model="llama3:8b")  # Specify the model name and version
import streamlit as st

col1, col2 = st.columns([1, 8])

with col1:
    st.image("logo/x.png", width=80)

with col2:
    st.markdown("""
    <h1 style="
        margin-bottom:0;
        padding-top:10px;
        font-size:42px;
        font-weight:700;
    ">
        OBAIA LLM
    </h1>

    <p style="
        margin-top:0;
        color:#94A3B8;
        font-size:18px;
    ">
        Ollama-Based Artificial Intelligence Assistant (LLM)
    </p>
    """, unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content" : "How can i help you?"

        }
    ]

# write message history
for msg in st.session_state.messages:
    st.chat_message(
        msg["role"], avatar= "🧑‍💻" if msg["role"] == "user" else "🤖"
    ).write(msg["content"])

# generate response
def generate_response():
    messages = [
        {"role":msg["role"] , "content": msg["content"]}
        for msg in st.session_state.messages
    ]

    prompt = messages[-1]["content"]  # Get the last user message as the prompt
    response = ollama.stream(input = prompt, messages = messages)
    full_response = ""
    for token in response:
        full_response += token
        yield token
    st.session_state["full messages"] = full_response


if prompt := st.chat_input():
    st.session_state.messages.append({"role":"user" , "content":prompt})
    st.chat_message("user",avatar="🧑‍💻").write(prompt)

    with st.chat_message("assistant", avatar="🤖"):
        response = st.write_stream(generate_response())

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )
