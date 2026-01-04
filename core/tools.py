# Basic tools (Search)

from langchain_community.tools import DuckDuckGoSearchRun
from crewai.tools import tool

class SearchTools:
    
    @tool("Internet Search")
    def search_internet(query: str):
        """
        Useful to search the internet for market trends, technical documentation,
        and design inspiration. Returns the search results strings.
        """
        search_tool = DuckDuckGoSearchRun()
        return search_tool.run(query)