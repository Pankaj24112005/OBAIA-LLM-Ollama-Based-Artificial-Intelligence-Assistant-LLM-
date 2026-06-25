# Ollama-Based Artificial Intelligence Assistant (LLM)

A locally hosted AI-powered Data Science Assistant built using **Streamlit**, **LangChain**, and **Ollama (Llama 3:8B)**. The application provides interactive, real-time responses to data science queries through a modern conversational interface while ensuring complete data privacy by running entirely on local infrastructure.

The project demonstrates the integration of Large Language Models (LLMs) with prompt engineering, response streaming, session management, and web-based user interfaces for domain-specific assistance.

---

## Key Features

* 🤖 Powered by Llama 3 (8B) through Ollama
* 💬 Interactive chat interface using Streamlit
* 📚 Data science-focused assistance through prompt engineering
* ⚡ Real-time token streaming responses
* 🧠 Conversation history using session state
* 🔒 Completely local execution without external APIs
* 🎨 Custom branding and chatbot interface
* 🏗️ Modular architecture for future extensions such as RAG and fine-tuning

---

## Problem Statement

Learning data science often requires quick access to explanations, concepts, algorithms, and practical guidance. Traditional search methods can be time-consuming and fragmented.

This project addresses that challenge by providing an AI-powered assistant capable of answering data science questions in a conversational and easy-to-understand manner while maintaining user privacy through local model execution.

---

## System Architecture

```text
┌───────────────────────────┐
│         User Input        │
│    Streamlit Chat UI      │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│    Streamlit Backend      │
│   Session State Manager   │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│       LangChain Layer     │
│ Prompt Engineering & LCEL │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│        Ollama Runtime     │
│   Local Inference Server  │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│       Llama 3 (8B)        │
│   Decoder-Only LLM Model  │
└───────────────────────────┘
```

---

## Model Architecture

The application uses **Llama 3 (8B)** as its foundational language model through Ollama.

This project does not perform additional training or fine-tuning on the model. Instead, domain specialization is achieved through carefully designed prompt engineering techniques.

### Base Model Specifications

| Attribute           | Value                            |
| ------------------- | -------------------------------- |
| Model Name          | Llama 3                          |
| Parameters          | 8 Billion                        |
| Architecture        | Decoder-Only Transformer         |
| Runtime Environment | Ollama                           |
| Inference Mode      | Local                            |
| Context Window      | 8K Tokens                        |
| Training Method     | Autoregressive Language Modeling |
| Deployment Type     | Self-Hosted                      |

---

## Application-Level Pipeline

```text
User Question
      │
      ▼
Prompt Engineering Layer
      │
      ▼
LangChain Processing
      │
      ▼
Llama 3 (8B) via Ollama
      │
      ▼
Streaming Response Generation
      │
      ▼
Streamlit User Interface
```

---

## Prompt Engineering Strategy

The chatbot behavior is controlled using a system prompt that guides the model to act as a data science expert.

```python
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert in data science and a helpful assistant. Your task is to provide clear, concise and easy-to-understand responses to users."
        ),
        ("user", "Question: {question}")
    ]
)
```

This enables domain-specific assistance without modifying the underlying model weights.

---

## Technical Workflow

The end-to-end workflow consists of the following stages:

1. User submits a question through the Streamlit interface.
2. Session state stores previous interactions.
3. LangChain formats the prompt and manages the inference pipeline.
4. Ollama forwards the request to the Llama 3 (8B) model.
5. Tokens are generated incrementally.
6. Responses are streamed back to the user interface.
7. Chat history is preserved throughout the session.

---

## Design Principles

The project is built around several engineering principles:

* Local-first AI execution
* Privacy-preserving interactions
* No dependency on external APIs
* Lightweight deployment architecture
* Real-time streaming responses
* Extensible and modular design
* Easy integration with future AI systems

# Technology Stack

| Layer              | Technology              |
| ------------------ | ----------------------- |
| Frontend           | Streamlit               |
| Backend            | Python                  |
| LLM Framework      | LangChain               |
| Model Runtime      | Ollama                  |
| Language Model     | Llama 3 (8B)            |
| State Management   | Streamlit Session State |
| Response Streaming | Ollama Stream API       |

---

## Project Structure

```text
Data-Science-Chatbot/
│
├── app.py
├── new.py
├── requirements.txt
├── README.md
│
├── logo/
│   └── x.png
│
└── assets/
```

### File Descriptions

| File             | Description                                                    |
| ---------------- | -------------------------------------------------------------- |
| app.py           | Main Streamlit chatbot with conversation history and streaming |
| new.py           | Prompt-template based implementation using LangChain LCEL      |
| requirements.txt | Python package dependencies                                    |
| logo/            | Application branding assets                                    |
| README.md        | Project documentation                                          |

---

## Installation Guide

### Clone the Repository

```bash
git clone https://github.com/Pankaj24112005/OBAIA-LLM-Ollama-Based-Artificial-Intelligence-Assistant-LLM-.git

cd data-science-chatbot
```

---

### Create a Virtual Environment

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

Current dependencies:

```text
langchain
langchain-core
langchain-community
langchain-openai
python-dotenv
streamlit
```

---

## Ollama Installation

Download Ollama from:

https://ollama.com/download

After installation, pull the Llama 3 model:

```bash
ollama pull llama3:8b
```

Verify successful installation:

```bash
ollama list
```

---

## Running the Application

Launch the primary chatbot application:

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## Alternative Implementation

The repository also includes an alternative implementation using:

* ChatPromptTemplate
* StrOutputParser
* LangChain Expression Language (LCEL)

Run the alternative version:

```bash
streamlit run new.py
```

---

## Example Queries

Users can ask questions such as:

* What is feature engineering?
* Explain the bias-variance tradeoff.
* What is overfitting in machine learning?
* Difference between supervised and unsupervised learning.
* How does gradient descent work?
* Explain random forests.
* What are transformers in deep learning?
* What is cross-validation?

---

## Performance Considerations

### Minimum Requirements

| Resource | Specification |
| -------- | ------------- |
| RAM      | 16 GB         |
| CPU      | 4 Cores       |
| Storage  | 10 GB         |
| GPU      | Optional      |

---

### Recommended Requirements

| Resource | Specification |
| -------- | ------------- |
| RAM      | 32 GB         |
| CPU      | 8+ Cores      |
| Storage  | SSD           |
| GPU      | NVIDIA GPU    |

---

## Future Enhancements

The project architecture supports several future improvements:

### Retrieval-Augmented Generation (RAG)

* PDF document analysis
* Research paper Q&A
* Knowledge base integration

### Advanced Features

* Persistent conversation history
* User authentication
* Multi-model support
* Fine-tuned domain-specific models
* Dark and light themes
* Voice-based interaction

### Deployment Enhancements

* Docker containerization
* Kubernetes support
* Cloud deployment
* CI/CD integration
* Monitoring and logging systems

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Large Language Models (LLMs)
* Prompt Engineering
* LangChain Expression Language (LCEL)
* Real-Time Response Streaming
* Session State Management
* Local AI Deployment
* Streamlit Application Development
* End-to-End AI System Integration

---

## License

This project is released under the MIT License.

---

## Author

**Pankaj Dilip Jadhav**

Data Science ,ML & AI Enthusiast

GitHub: https://github.com/Pankaj24112005

LinkedIn: https://www.linkedin.com/in/pankaj-jadhav-82453a2a7/
