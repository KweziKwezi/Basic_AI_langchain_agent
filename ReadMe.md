# Structured Research Assistant Agent

A tool-calling AI research assistant built with **Python**, **LangChain**, **OpenAI (`gpt-4o-mini`)**, and **Pydantic**. Given a research query, the agent autonomously searches the web and Wikipedia, synthesizes verified sources, enforces a strict Pydantic output schema, and optionally saves timestamped research notes to disk.

## Key Features

- **Autonomous Tool-Calling Loop:** Uses LangChain's `create_agent` to decide when to query live web search (`ddgs`), look up background summaries (`wikipedia`), or save results to a local file.
- **Deterministic Structured Outputs:** Enforces a `ResearchResponse` Pydantic schema (`topic`, `summary`, `sources`, `tools_used`) so responses are always type-safe and machine-readable.
- **Lightweight Custom Tools:** Implements modular `@tool` functions directly over `ddgs` and `wikipedia`, avoiding legacy community wrapper bloat and ensuring full compatibility with Python 3.13+.

## Project Structure

```text
Ai agent/
├── main.py              # Agent setup, Pydantic schema, and execution entry point
├── tools.py             # Custom @tool definitions (web search, Wikipedia lookup, file export)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (excluded from Git)
└── .gitignore           # Ignores venv, .env, cache files, and generated outputs
```

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd "Ai agent"
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *(Or install directly: `pip install langchain langchain-openai pydantic python-dotenv ddgs wikipedia`)*

4. **Configure your API key**
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Usage

Run the agent from your terminal:

```bash
python main.py
```

### Example Output (`ResearchResponse`)

```json
{
  "topic": "Capital of France",
  "summary": "Paris is the capital and most populous city of France, serving as the country's political, economic, and cultural center.",
  "sources": [
    "https://wikipedia.org"
  ],
  "tools_used": [
    "wiki_tool"
  ]
}
```

## Tech Stack

- **LLM & Orchestration:** OpenAI (`gpt-4o-mini`), LangChain (`create_agent`)
- **Validation & Schemas:** Pydantic v2
- **Information Retrieval:** DuckDuckGo Search (`ddgs`), Wikipedia API (`wikipedia`)
