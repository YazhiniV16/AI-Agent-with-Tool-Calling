# AI Agent with Tool Calling

A Python-based AI Agent built using **Ollama, Qwen 2.5, and Streamlit**. The agent understands user questions, selects appropriate tools, executes Python functions, and returns responses through a web-based chat interface.

## Project Overview

This project demonstrates how an AI agent can interact with external tools instead of only generating text.

The agent uses Ollama's tool-calling capability to decide which Python function should handle a user's request.

## Features

- AI-powered conversational interface.
- Automatic tool selection using Ollama.
- Calculator for mathematical operations.
- Date and time retrieval.
- Web search using DuckDuckGo.
- Currency conversion using an exchange-rate API.
- Conversation memory during an active session.
- Tool execution visibility in Streamlit.
- Error handling for tool execution.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Ollama | Local LLM execution |
| Qwen 2.5 3B | Language model |
| Streamlit | Web application interface |
| Requests | API requests |
| DDGS | Web search |

## Project Architecture

```text
User
  |
  v
Streamlit Chat Interface
  |
  v
AI Agent
  |
  v
Ollama - Qwen 2.5
  |
  v
Tool Registry
  |
  +---- Calculator
  |
  +---- Date and Time
  |
  +---- Web Search
  |
  +---- Currency Conversion
  |
  v
Tool Execution Results
  |
  v
AI Generated Response
  |
  v
User
```

## Project Structure

```text
AI_Agent_Tool_Calling/
|
|-- agent/
|   |-- agent.py
|   |-- tool_registry.py
|
|-- tools/
|   |-- calculator.py
|   |-- date_time.py
|   |-- web_search.py
|   |-- currency.py
|
|-- app.py
|-- test_agent.py
|-- test_calculator.py
|-- test_date_time.py
|-- test_web_search.py
|-- test_currency.py
|-- test_registry.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd AI_Agent_Tool_Calling
```

Replace `YOUR_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Create a virtual environment

```bash
py -3.12 -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull qwen2.5:3b
```

Make sure the Ollama service is running before starting the application.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Example Queries

| User Query | Tool Used |
|---|---|
| What is 125 multiplied by 8? | Calculator |
| What time is it? | Date and Time |
| Search for Python AI agent tutorials | Web Search |
| Convert 100 USD to INR | Currency Conversion |

## How It Works

1. The user submits a question through the Streamlit interface.
2. The AI model analyses the question.
3. The model selects an appropriate registered tool when needed.
4. The agent executes the corresponding Python function.
5. The result is returned to the AI model.
6. The model generates a natural-language response.
7. Conversation history is maintained during the active session.

## Application Screenshot

![AI Agent Chatbot](screenshots/ai_agent_chatbot.png)

## Future Improvements

- Add more tools and integrations.
- Implement persistent conversation storage.
- Add automated unit testing.
- Improve tool argument validation.
- Deploy the application to a cloud platform.

## Disclaimer

Currency conversion results depend on the exchange-rate API and may change over time. Web search results depend on the availability and response of the search provider.

## Author

**Yazhini Vasu**

AI Agent Development | Python | Generative AI | Data Engineering