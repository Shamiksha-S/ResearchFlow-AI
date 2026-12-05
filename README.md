# ResearchFlow AI – Multi-Agent Research Assistant

ResearchFlow AI is an AI-powered research assistant that uses multiple intelligent agents to search the web, analyze information, summarize findings, and generate structured research reports automatically.

## Features

- **Automated Web Research:** Searches the internet for relevant information using DuckDuckGo.
- **Multi-Agent Collaboration:** Uses three specialized AI agents to complete the research workflow.
- **Intelligent Summarization:** Extracts important findings and insights from collected information.
- **Report Generation:** Produces structured research reports in Markdown format.
- **Interactive Web Interface:** Provides an easy-to-use interface built with Gradio.
- **Google Gemini Integration:** Uses Gemini 3.5 Flash Lite to power the AI agents.

## AI Agents

1. **Senior Web Researcher:** Searches the web and collects relevant information and source URLs.
2. **Research Summarizer:** Analyzes the collected information and identifies key insights.
3. **Research Report Writer:** Generates a professional report with an introduction, findings, analysis, conclusion, and references.

## Technology Stack

- Python
- CrewAI
- Google Gemini API
- DuckDuckGo Search (DDGS)
- Gradio
- Python Dotenv

## Project Structure

```text
ResearchFlow-AI/
│
├── app.py
├── agents.py
├── crew.py
├── search_tool.py
├── test_agents.py
├── test_crew.py
├── test_search.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Shamiksha-S/ResearchFlow-AI.git
cd ResearchFlow-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a `.env` file in the project directory and add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 6. Run the Application

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:7860
```

## How It Works

1. Enter a research