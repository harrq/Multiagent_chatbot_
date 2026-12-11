 Multi-Agent Research System

An AI-powered research assistant that automates web research, content extraction, report generation, and report evaluation. The system combines LangChain agents, Groq-hosted language models, Tavily Search, BeautifulSoup, and LCEL Runnables with a simple web interface built using FastAPI, HTML, CSS, and JavaScript.

## Features

- **Intelligent web search:** Finds relevant online information and source URLs using Tavily.
- **Deep content extraction:** Retrieves and extracts readable webpage content using Requests and BeautifulSoup.
- **Multi-agent workflow:** Dedicated search and reader agents use a ReAct-style tool-calling loop.
- **Report generation:** Produces structured research reports with an introduction, key findings, conclusion, and sources.
- **Report evaluation:** A critic reviews the report, assigns a score out of 10, and suggests improvements.
- **LCEL pipelines:** Uses composable Runnables for report generation and evaluation instead of legacy `LLMChain` implementations.
- **Web interface:** Enter a topic, view research results and critic feedback, and copy the generated report.
- **API integration:** FastAPI connects the frontend to the Python research pipeline.

## System Architecture

```mermaid
flowchart TD
    A[User Research Topic] --> B[FastAPI Backend]
    B --> C[Search Agent]
    C <--> D[Tavily Search Tool]
    C --> E[Reader Agent]
    E <--> F[BeautifulSoup Scraping Tool]
    C --> G[Combine Research Data]
    E --> G
    G --> H[Writer LCEL Runnable]
    H --> I[Critic LCEL Runnable]
    H --> J[Research Report and Feedback]
    I --> J
    J --> K[Frontend UI]
```

### Components

| Component | Responsibility |
| --- | --- |
| Search Agent | Finds relevant information and URLs using Tavily |
| Reader Agent | Extracts detailed content from selected websites |
| Writer Runnable | Generates a structured research report |
| Critic Runnable | Reviews the report and provides a score and feedback |
| FastAPI | Exposes the research pipeline through an HTTP API |
| Frontend | Displays reports, feedback, search results, and extracted content |

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Backend and research logic |
| LangChain | Agent creation and tool integration |
| LangGraph | Agent execution runtime |
| Groq / ChatGroq | LLM inference and tool calling |
| Tavily | Web search |
| BeautifulSoup4 & Requests | Web scraping and content extraction |
| LCEL & Runnables | Writer and critic pipelines |
| FastAPI & Uvicorn | Backend API and web server |
| HTML, CSS, JavaScript | Responsive frontend |
| python-dotenv | Environment variable management |
| Pydantic | Request validation |
| uv | Python environment and dependency management |

## Project Structure

```text
Multi_agent_system/
├── agents.py           # Search and reader agents; writer and critic Runnables
├── tools.py            # Tavily and BeautifulSoup tools
├── pipeline.py         # Sequential research workflow
├── app.py              # FastAPI application
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment configuration
├── .gitignore          # Excludes secrets and virtual environments
├── README.md           # Project documentation
└── frontend/
    ├── index.html      # User interface
    ├── style.css       # Styling
    └── script.js       # API requests and result rendering
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Multi-agent-research-system.git
cd Multi-agent-research-system
```

Replace `YOUR_USERNAME` and the repository name if necessary.

### 2. Create a virtual environment

Python 3.11 or 3.12 and `uv` are recommended.

```powershell
uv venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`.

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
uv pip install langchain-groq fastapi uvicorn
```

Ensure `langchain-groq`, `fastapi`, and `uvicorn` are also listed in `requirements.txt` for reproducible setup.

### 4. Configure API keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

- [Groq API keys](https://console.groq.com/keys)
- [Tavily API dashboard](https://app.tavily.com/)

The Groq version uses `ChatGroq` in `agents.py`. Configure a model available to your API key that supports tool calling (for example, `openai/gpt-oss-120b`, if available).

Never commit real API keys or the `.env` file to GitHub.

### 5. Run the terminal application

```bash
uv run pipeline.py
```

Enter a research topic when prompted.

### 6. Run the web application

```bash
uv run uvicorn app:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## How It Works

1. The user enters a research topic in the web interface or terminal.
2. The search agent uses Tavily to find relevant sources.
3. The reader agent selects URLs and uses BeautifulSoup to extract detailed text.
4. The pipeline combines the search results and extracted content.
5. The writer Runnable generates a structured research report.
6. The critic Runnable reviews the report and produces a score and feedback.
7. The final report and research data are returned to the user.

The writer and critic use LCEL composition:

```python
writer_chain = writer_prompt | llm | StrOutputParser()
critic_chain = critic_prompt | llm | StrOutputParser()
```

## API Endpoint

**POST** `/api/research`

Example request:

```json
{
  "topic": "Applications of artificial intelligence in healthcare"
}
```

The response includes the following fields:

| Field | Description |
| --- | --- |
| `topic` | User's research topic |
| `search_results` | Search agent output |
| `scraped_content` | Reader agent output |
| `report` | Generated research report |
| `feedback` | Critic evaluation |

Interactive API documentation is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Limitations

- Some websites block automated scraping or require JavaScript rendering.
- API availability, rate limits, and model access depend on the configured providers.
- The critic reviews the generated report but does not independently verify every claim. Users should check original sources for important information.
- The current pipeline generates feedback but does not automatically revise the report.
- This is a local development application. Public deployment requires additional safeguards, including URL validation, private-network access restrictions, authentication, and rate limiting.

## Future Enhancements

- Automatic report revision based on critic feedback
- Real-time agent progress tracking
- Parallel research and source comparison
- Research history and report export
- Improved source verification and citation handling
- Provider fallback and enhanced error handling

## Contributing

Contributions, suggestions, and bug reports are welcome. Fork the repository, create a feature branch, and open a pull request with your changes.
