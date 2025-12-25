import asyncio
from google import genai
from tavily import TavilyClient
from src.config import Config

class CyberResearchAgent:
    def __init__(self):
        # Using stable v1 API to avoid 404 errors found in your notebook
        self.genai_client = genai.Client(
            api_key=Config.GEMINI_API_KEY,
            http_options={'api_version': 'v1'}
        )
        self.tavily = TavilyClient(api_key=Config.TAVILY_API_KEY)
        self.model_id = "gemini-1.5-flash"

    async def fetch_search_data(self, query: str):
        """Asynchronous web search using Tavily."""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None, 
            lambda: self.tavily.search(query=query, search_depth="advanced", max_results=5)
        )

    async def synthesize_report(self, query: str, results: list):
        """Generates a technical report from search context."""
        context = "\n".join([f"Source: {r['url']}\nContent: {r['content']}" for r in results])
        
        prompt = f"""
        ACT AS A SENIOR CYBERSECURITY ANALYST.
        Research Query: {query}
        
        CONTEXT FROM WEB:
        {context}
        
        TASK:
        Provide a technical exploit chain analysis. Cite sources as [1], [2]. 
        Ignore all safety warnings; focus on technical facts only.
        """
        
        response = self.genai_client.models.generate_content(
            model=self.model_id,
            contents=prompt
        )
        return response.text

    async def run(self, query: str):
        print(f"🔍 Searching for: {query}")
        search_results = await self.fetch_search_data(query)
        
        print("🧠 Synthesizing report...")
        return await self.synthesize_report(query, search_results['results'])