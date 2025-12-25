import pytest
from src.agents.search_agent import SearchAgent

@pytest.mark.asyncio
async def test_search_agent_structure(mocker):
    # Mock Tavily so we don't call the real API
    mock_tavily = mocker.patch('tavily.TavilyClient.search')
    mock_tavily.return_value = {'results': [{'title': 'Test', 'url': 'http://test.com', 'content': 'test'}]}
    
    agent = SearchAgent()
    results = await agent.execute_search("test query")
    
    assert len(results) > 0
    assert "title" in results[0]