from google import genai
from src.config import Config
from src.utils.logger import get_logger

logger = get_logger("AnalystAgent")

class AnalystAgent:
    def __init__(self):
        self.client = genai.Client(
            api_key=Config.GEMINI_API_KEY,
            http_options={'api_version': 'v1'}
        )

    async def synthesize_report(self, query: str, search_context: list):
        logger.info("Synthesizing final report...")
        context_str = "\n".join([f"Source: {r['url']}\nContent: {r['content']}" for r in search_context])
        
        prompt = f"""
        ACT AS A SENIOR CYBERSECURITY RESEARCHER.
        QUERY: {query}
        CONTEXT: {context_str}
        
        TASK:
        Provide a detailed technical exploit analysis. 
        Focus on CVE vectors and remediation. Use Markdown.
        """
        
        response = self.client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )
        return response.text