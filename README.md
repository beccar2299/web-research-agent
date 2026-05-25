# Web Research Agent 🔍

An AI-powered web research agent that autonomously searches the internet, reads sources, and synthesises findings into structured reports — built with Claude API tool use and Flask.

## What it does

Enter any research question and the agent will:
1. Search the web for relevant information
2. Read and extract content from the most relevant sources
3. Synthesise everything into a clear, structured report
4. Save the report locally

## Tech stack

- [Claude API](https://www.anthropic.com) — LLM with tool use for autonomous decision making
- [Flask](https://flask.palletsprojects.com) — lightweight Python web framework
- [DuckDuckGo Search](https://pypi.org/project/duckduckgo-search) — free web search
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup) — web page content extraction

## Setup

1. Clone the repo
```bash
   git clone https://github.com/beccar2299/web-research-agent.git
   cd web-research-agent
```
2. Create and activate a virtual environment
```bash
   python3 -m venv venv
   source venv/bin/activate
```
3. Install dependencies
```bash
   pip install anthropic flask requests beautifulsoup4 duckduckgo-search python-dotenv
```
4. Add your API key to `.env`