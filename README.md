<div align="center">
  <h1>🤖 Multi-Agent AI Research System</h1>
  <p><strong>An autonomous, multi-agent AI pipeline for deep research, analysis, and report generation.</strong></p>
  
  [![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
  [![LangChain](https://img.shields.io/badge/LangChain-Enabled-lightgrey)](https://langchain.com/)
  [![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B.svg)](https://streamlit.io/)
  [![Mistral AI](https://img.shields.io/badge/Mistral-AI-orange)](https://mistral.ai/)
</div>

<br>

## 📖 Overview

The **Multi-Agent AI Research System** is an intelligent, automated pipeline designed to conduct deep research on any given topic. By leveraging the power of Large Language Models (Mistral AI via LangChain) and specialized AI agents, the system autonomously searches the web, reads web pages in-depth, drafts comprehensive research reports, and even critiques its own work to ensure quality and factual accuracy.

The project comes with a beautiful, user-friendly **Streamlit** web interface, allowing users to initiate research and view the detailed findings across different stages of the process.

## ✨ Key Features

- **🕸️ Autonomous Web Searching**: Uses the `TavilyClient` API to find recent, reliable sources and intelligence on the specified topic.
- **📖 Deep Content Extraction**: Scrapes and parses the most relevant web pages (via `BeautifulSoup`) to gather rich, detailed text for analysis.
- **✍️ Automated Report Generation**: A dedicated writer agent synthesizes the gathered information into a structured, professional report (Introduction, Key Findings, Conclusion, Sources).
- **🧐 Self-Critique & Evaluation**: A specialized critic agent reviews the drafted report, scoring it out of 10 and providing constructive feedback on strengths and areas for improvement.
- **🖥️ Streamlit Web Interface**: A clean, tabbed dashboard to review the final report, critic feedback, search intelligence, and raw scraped content.

---

## 🏗️ System Architecture

The application is built using a modular, pipeline-driven architecture. 

```mermaid
graph TD
    A[User Input via Streamlit UI] --> B(Search Agent)
    B -->|Tavily Web Search| C{Search Results Gathered}
    C --> D(Reader Agent)
    D -->|BeautifulSoup Web Scraping| E{Deep Content Extracted}
    E --> F(Writer Chain)
    C --> F
    F -->|Drafts structured report| G{Initial Research Report}
    G --> H(Critic Chain)
    H -->|Evaluates & scores| I[Final Output: Report + Feedback]
```

### 📂 Project Structure

- `ui.py`: The Streamlit web interface for interacting with the system.
- `pipeline.py`: The core orchestrator that executes the 4-step research workflow (Search -> Read -> Write -> Critic).
- `agents.py`: Defines the LangChain agents and prompt chains (`search_agent`, `reader_agent`, `writer_chain`, `critic_chain`) powered by Mistral AI.
- `tools.py`: Contains the custom LangChain tools `web_search` (using Tavily) and `scrap_url` (using Requests/BeautifulSoup).
- `requirements.txt`: The project dependencies.
- `.env`: (Required) Stores your sensitive API keys.

---

## 🚀 Getting Started

### 1. Prerequisites

Ensure you have Python 3.9+ installed. You will also need API keys for:
- **Mistral AI**: To power the LangChain LLM models.
- **Tavily**: To enable the search agent's web browsing capabilities.

### 2. Installation

Clone the repository and install the required dependencies:

```bash
# Clone the repository (if applicable)
# git clone <repository-url>
# cd ai-research-system

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
pip install streamlit langchain-mistralai tavily-python
```
*(Note: Ensure `streamlit` and `langchain-mistralai` are installed as they are required by the source code).*

### 3. Environment Variables

Create a `.env` file in the root directory and add your API keys:

```env
MISTRAL_API_KEY="your_mistral_api_key_here"
TAVILY_API_KEY="your_tavily_api_key_here"
```

### 4. Running the Application

You can interact with the system via the Streamlit web app:

```bash
streamlit run ui.py
```

Alternatively, you can run the pipeline directly from your terminal for quick testing:

```bash
python pipeline.py
```

---

## 🧑‍💻 How It Works Under the Hood

The research pipeline (`pipeline.py`) operates in 4 distinct phases:

1. **Step 1: Search Agent**: Prompted to find reliable sources for the topic. It invokes the `web_search` tool, returning titles, URLs, and snippets.
2. **Step 2: Reader Agent**: Evaluates the search results, picks the most relevant URL, and invokes the `scrap_url` tool to extract clean text content up to 3000 characters.
3. **Step 3: Writer Chain**: A ChatPromptTemplate feeds both the search intelligence and the deep-read content into the LLM, instructing it to draft a highly factual, professionally structured report.
4. **Step 4: Critic Chain**: The generated report is fed into a sharp, constructive critic prompt. The LLM evaluates the report, assigning it a strict score out of 10 along with a breakdown of its strengths and weaknesses.

## 🛠️ Technology Stack

- **Framework:** LangChain & Streamlit
- **LLM Provider:** Mistral AI (`mistral-small-2506`)
- **Search API:** Tavily Client
- **Web Scraping:** BeautifulSoup4, Requests
- **Environment:** Python `dotenv`

---
<div align="center">
  <i>Developed with ❤️ for automated AI research.</i>
</div>
