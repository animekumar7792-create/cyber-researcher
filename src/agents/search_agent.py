import asyncio
from tavily import TavilyClient
from src.config import Config
from src.utils.logger import get_logger, SearchCache

logger = get_logger("SearchAgent")

class SearchAgent:
    def __init__(self):
        self.client = TavilyClient(api_key=Config.TAVILY_API_KEY)
        self.cache = SearchCache()

    async def execute_search(self, query: str):
        # 1. Check Cache
        cached_data = self.cache.get(query)
        if cached_data:
            return cached_data

        # 2. If not in cache, hit API
        loop = asyncio.get_event_loop()
        response = await loop.run_in_executor(None, lambda: self.client.search(
            query=query, search_depth="advanced", max_results=5
        ))
        
        # 3. Save to Cache
        self.cache.set(query, response['results'])
        return response['results']