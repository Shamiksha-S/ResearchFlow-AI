
from ddgs import DDGS
from crewai.tools import tool


@tool("Web Search Tool")
def search_web(query: str) -> str:
    """Search the internet for relevant information about a topic."""

    try:
        results = DDGS().text(
            query,
            max_results=5,
            backend="auto"
        )

        if not results:
            return "No search results found. Try a different query."

        formatted_results = []

        for index, result in enumerate(results, start=1):
            formatted_results.append(
                f"Result {index}\n"
                f"Title: {result.get('title', 'No title')}\n"
                f"URL: {result.get('href', 'No URL')}\n"
                f"Summary: {result.get('body', 'No description')}"
            )

        return "\n\n".join(formatted_results)

    except Exception as error:
        return f"Web search failed: {error}"
