from langchain.tools import tool
import requests
from tavily import TavilyClient
import os
import rich
from bs4 import BeautifulSoup#extract content from website  
from dotenv import load_dotenv
load_dotenv()

tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def web_search(querry: str) -> str:
    """Search the web for recent and reliable information."""

    print(f"\n[Tavily] Searching: {querry}", flush=True)

    try:
        result = tavily.search(
            querry,
            max_results=5,
            search_depth="basic",
            timeout=30
        )

        print("[Tavily] Search completed.", flush=True)

        out = []

        for r in result["results"]:
            out.append(
                f"Title: {r['title']}\n"
                f"URL: {r['url']}\n"
                f"Snippet: {r['content'][:500]}\n"
            )

        return "\n".join(out)

    except Exception as e:
        print(f"[Tavily Error] {e}", flush=True)
        return f"Search failed: {e}"


@tool
def search_depth(url: str) -> str:
    """Extract detailed information from a given website URL."""

    try:
        headers = {
            "User-Agent": "MultiAgentResearch/1.0 "
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        content = "\n".join(
            p.get_text(separator=" ", strip=True)
            for p in paragraphs
        )

        return content[:10000]

    except requests.RequestException as e:
        return f"Error fetching website: {e}"

