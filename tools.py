import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS

# ── 1. Web Search ─────────────────────────────────────────────


def web_search(query: str, max_results: int = 5) -> list:
    """Search the web using DuckDuckGo and return results."""
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append({
                "title": r["title"],
                "url": r["href"],
                "snippet": r["body"]
            })
    return results

# ── 2. Read URL ───────────────────────────────────────────────


def read_url(url: str, max_chars: int = 3000) -> str:
    """Fetch a webpage and extract its main text content."""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove scripts and styles
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)
        # Return only the first max_chars characters
        return text[:max_chars]
    except Exception as e:
        return f"Error reading URL: {str(e)}"

# ── 3. Save Report ────────────────────────────────────────────


def save_report(filename: str, content: str) -> str:
    """Save a research report to a text file."""
    try:
        filepath = f"reports/{filename}.txt"
        import os
        os.makedirs("reports", exist_ok=True)
        with open(filepath, "w") as f:
            f.write(content)
        return f"Report saved to {filepath}"
    except Exception as e:
        return f"Error saving report: {str(e)}"


# ── 4. Tool definitions for Claude ───────────────────────────
# This is what we pass to the Claude API so it knows what tools exist
TOOL_DEFINITIONS = [
    {
        "name": "web_search",
        "description": "Search the web for information on a topic. Returns a list of results with titles, URLs and snippets.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query"
                },
                "max_results": {
                    "type": "integer",
                    "description": "Maximum number of results to return (default 5)"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "read_url",
        "description": "Fetch and read the content of a webpage. Use this to get more detail from a search result.",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The URL to read"
                }
            },
            "required": ["url"]
        }
    },
    {
        "name": "save_report",
        "description": "Save the final research report to a file.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "The filename to save to (no extension)"
                },
                "content": {
                    "type": "string",
                    "description": "The full report content to save"
                }
            },
            "required": ["filename", "content"]
        }
    }
]
