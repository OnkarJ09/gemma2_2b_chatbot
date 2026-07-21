# Ollama Streamlit Chatbot

A local chatbot interface built with Streamlit and LangChain, powered by Ollama.

This project lets you run a private, offline LLM chatbot on your local machine using the Gemma 2 model.

## Features

- **Local Inference:** Fully private chatbot execution, no data leaves your machine.
- **LangChain Integration:** Utilizes LangChain's prompt templates and output parsers.
- **Streamlit Interface:** Minimal, clean web UI for interactive conversation.

## Setup Instructions

### 1. Prerequisites

Ensure you have **Ollama** installed on your system. If not, download it from [ollama.com](https://ollama.com).

Once installed, pull the default model used in this application:
```bash
ollama pull gemma2:2b
```

### 2. Installation

Clone this repository or navigate to the project directory, then set up your environment:

```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate

# Install the required dependencies
pip install -r requirements.txt
```

## Running the Application

Start the Streamlit application by running:

```bash
streamlit run app.py
```

Open your browser to the URL displayed in the terminal (usually `http://localhost:8501`) to start chatting!
