import asyncio
import sys
from rich.console import Console
from rich.panel import Panel
from rich.status import Status
from src.config import Config
from src.agents.search_agent import SearchAgent
from src.agents.analyst_agent import AnalystAgent

console = Console()

async def run_pipeline(query: str):
    try:
        Config.validate()
        searcher = SearchAgent()
        analyst = AnalystAgent()

        with console.status(f"[bold green]Working on: {query}...", spinner="dots"):
            # Step 1: Search
            raw_data = await searcher.execute_search(query)
            
            # Step 2: Synthesis
            report = await analyst.synthesize_report(query, raw_data)

        console.print(Panel(report, title="[bold cyan]Cyber Research Report", border_style="blue"))

    except Exception as e:
        console.print(f"[bold red]❌ System Error:[/bold red] {str(e)}")

if __name__ == "__main__":
    user_query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "CVE-2025-55182 analysis"
    asyncio.run(run_pipeline(user_query))