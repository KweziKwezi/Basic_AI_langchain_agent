from datetime import datetime
from ddgs import DDGS
import wikipedia
from langchain.tools import tool

@tool
def search_tool(query: str) -> str:
    """Search the web for current information and return titles, URLs, and snippets."""
    results = DDGS().text(query, max_results=5)
    if not results:
        return "No web results found."
    return "\n\n".join(
        f"Title: {r['title']}\nURL: {r['href']}\nSnippet: {r['body']}"
        for r in results
    )

@tool
def wiki_tool(query: str) -> str:
    """Search Wikipedia for background facts and summaries on a topic."""
    try:
        return wikipedia.summary(query, sentences=4)
    except wikipedia.DisambiguationError as e:
        return f"Topic is ambiguous. Try one of these: {', '.join(e.options[:5])}"
    except wikipedia.PageError:
        return "No Wikipedia page found for that query."

@tool
def save_to_txt(data: str, filename: str = "research_output.txt") -> str:
    """Save structured research output to a text file with a timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"--- Research Output ({timestamp}) ---\n{data}\n\n"
    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)
    return f"Data successfully saved to {filename}"
