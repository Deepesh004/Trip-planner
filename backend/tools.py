import os
import httpx
import json
from typing import Dict, Any, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class WebSearchTool:
    """Tool for web search functionality"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("SERPAPI_KEY")
        self.base_url = "https://serpapi.com/search.json"

    async def search(self, query: str, num_results: int = 5) -> Dict[str, Any]:
        """Search the web for information"""
        if not self.api_key:
            return {"error": "SERPAPI_KEY not configured"}

        try:
            params = {
                "q": query,
                "num": num_results,
                "api_key": self.api_key
            }

            async with httpx.AsyncClient() as client:
                response = await client.get(self.base_url, params=params)
                response.raise_for_status()
                data = response.json()

            return {
                "results": data.get("organic_results", []),
                "answer_box": data.get("answer_box"),
                "knowledge_graph": data.get("knowledge_graph")
            }

        except Exception as e:
            logger.error(f"Web search error: {str(e)}")
            return {"error": str(e)}


class WeatherTool:
    """Tool for weather information"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENWEATHER_API_KEY")
        self.base_url = "https://api.openweathermap.org/data/2.5"

    async def get_weather(self, city: str, country_code: str = "") -> Dict[str, Any]:
        """Get current weather for a location"""
        if not self.api_key:
            return {"error": "OPENWEATHER_API_KEY not configured"}

        try:
            location = f"{city},{country_code}" if country_code else city
            params = {
                "q": location,
                "appid": self.api_key,
                "units": "metric"
            }

            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.base_url}/weather", params=params)
                response.raise_for_status()
                data = response.json()

            return {
                "location": data.get("name"),
                "country": data.get("sys", {}).get("country"),
                "temperature": data.get("main", {}).get("temp"),
                "humidity": data.get("main", {}).get("humidity"),
                "description": data.get("weather", [{}])[0].get("description"),
                "wind_speed": data.get("wind", {}).get("speed")
            }

        except Exception as e:
            logger.error(f"Weather API error: {str(e)}")
            return {"error": str(e)}


class ToolManager:
    """Manager for all available tools"""

    def __init__(self):
        self.web_search = WebSearchTool()
        self.weather = WeatherTool()

    async def execute_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """Execute a specific tool"""
        if tool_name == "web_search":
            return await self.web_search.search(kwargs.get("query", ""))
        elif tool_name == "weather":
            return await self.weather.get_weather(
                kwargs.get("city", ""),
                kwargs.get("country_code", "")
            )
        else:
            return {"error": f"Unknown tool: {tool_name}"}
