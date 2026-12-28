# Groq Enterprise Knowledge Assistant

An AI-powered enterprise knowledge assistant built using the Groq API and Python. It helps employees retrieve internal company information, search the web for external information, and perform calculations through AI tool calling.

## Features

- **Enterprise Knowledge Search:** Retrieves information from an internal JSON knowledge base.
- **Web Search:** Searches the web for external information using DDGS.
- **Calculator:** Executes mathematical expressions using a safe AST-based evaluator.
- **AI Tool Calling:** Uses Groq Chat Completions API to select and execute tools.
- **Usage Monitoring:** Tracks input tokens, output tokens, total tokens, API latency, tool calls, and errors.
- **Cost Estimation:** Calculates estimated API costs using configurable model pricing assumptions.
- **Structured Knowledge Base:** Stores sample enterprise policies in JSON.
- **Automated Testing:** Includes unit tests for core tools.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM Provider | Groq |
| Model | openai/gpt-oss-20b |
| API Integration | Groq Python SDK |
| Web Search | DDGS |
| Knowledge Storage | JSON |
| Data Validation | Python AST |
| Monitoring | Custom Python module |
| Testing | unittest |
| Environment Management | Python venv |

## Project Structure

```text
groq-enterprise-knowledge-assistant/
│
├── agent/
│   └── assistant.py
│
├── tools/
│   ├── knowledge_search.py
│   ├── web_search.py
│   └── calculator.py
│
├── knowledge_base/
│   └── knowledge.json
│
├── metrics/
│   └── monitor.py
│
├── reports/
│   ├── metrics.json
│   └── cost-performance.md
│
├── docs/
│   ├── design-review.md
│   └── architecture.md
│
├── tests/
│   └── test_tools.py
│
├── config.py
├── app.py
├── test_connection.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/HarishRajavarapu/groq-enterprise-knowledge-assistant.git
cd groq-enterprise-knowledge-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=openai/gpt-oss-20b
MAX_TOKENS=2048
TEMPERATURE=0.2
```

Replace the placeholder with your own Groq API key. Never commit `.env` to GitHub.

### 5. Run the assistant

```bash
python -m agent.assistant
```

## Usage Examples

**Internal policy question**

```text
Employee: What is the company work from home policy?
```

The assistant searches the internal knowledge base and returns relevant policy information.

**Calculator**

```text
Employee: Calculate 250 multiplied by 4 plus 150
```

Expected result:

```text
1,150
```

**External web search**

```text
Employee: Search the web for enterprise AI knowledge management.
```

The assistant invokes the web search tool and summarizes the returned information.

**Usage metrics**

```text
Employee: metrics
```

Displays token usage, latency, tool calls, errors, and estimated API costs.

To close the application:

```text
Employee: exit
```

## Automated Testing

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

Current test coverage includes:

- Calculator arithmetic.
- Calculator input validation.
- Internal knowledge search.
- Empty-query handling.

**Latest test result:** 5 tests passed.

## Monitoring and Cost Optimization

The monitoring module records:

- Input and output tokens.
- Total token consumption.
- API request latency.
- Tool-call activity.
- Error rate.
- Estimated API cost.

Cost estimates use configured model pricing assumptions and should not be treated as actual account billing.

See `reports/cost-performance.md` for the cost and performance analysis.

## Architecture and Design

The architecture and design review are available in:

- `docs/architecture.md`
- `docs/design-review.md`
- `reports/cost-performance.md`

## Important Implementation Limitations

This repository is a Groq-based implementation of an enterprise knowledge assistant architecture exercise.

It does not implement Anthropic's native Messages API, Extended Thinking, or `cache_control` prompt caching. Groq API usage and any cached-token reporting are separate capabilities and should not be considered equivalent to Anthropic's features.

The current implementation is a prototype using a local demonstration knowledge base and command-line interface. Production authentication, enterprise database integration, document ingestion, and a web interface are proposed architectural extensions, not completed features.

## Future Enhancements

- Semantic search using embeddings.
- Enterprise database integration.
- Document ingestion and indexing.
- User authentication and role-based access control.
- Web-based user interface.
- Improved source attribution and audit logging.
- Expanded automated testing.

## Author

**Harish Rajavarapu**

GitHub: https://github.com/HarishRajavarapu

---

*Developed as an enterprise AI knowledge assistant architecture project using Groq and Python.*