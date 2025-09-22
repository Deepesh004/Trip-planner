import os
import json
import time
from typing import Dict, Any, List, Optional
from openai import AsyncOpenAI
import logging

logger = logging.getLogger(__name__)


class LLMClient:
    """Client for LLM interactions with two-pass planning"""

    def __init__(self, api_key: Optional[str] = None):
        api_key = api_key or os.getenv("OPENAI_API_KEY")
        print(f"🔑 API Key loaded: {'✅ Present' if api_key else '❌ Missing'}")
        if api_key:
            print(f"🔑 API Key starts with: {api_key[:10]}...")
        else:
            print("❌ No API key found in environment")

        if not api_key:
            raise ValueError("OpenAI API key is required")

        try:
            self.client = AsyncOpenAI(api_key=api_key)
        except TypeError as e:
            if "proxies" in str(e):
                # Try without proxies parameter if it's causing issues
                import httpx
                self.client = AsyncOpenAI(
                    api_key=api_key,
                    http_client=httpx.AsyncClient()
                )
            else:
                raise
        self.model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

    async def generate_outline(self, goal: str) -> str:
        """Generate initial outline for the goal"""
        prompt = f"""
You are a task planning assistant. Given a goal, create a structured outline of steps needed to accomplish it.

Goal: {goal}

Please provide a clear, actionable outline with the following structure:
1. Main objectives
2. Key steps to accomplish the goal
3. Potential challenges or considerations
4. Resources that might be needed

Format your response as a structured outline with clear sections and bullet points.
"""

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(f"Error generating outline: {str(e)}")
            return f"Error generating outline: {str(e)}"

    async def enrich_plan(self, outline: str, tool_results: Dict[str, Any]) -> str:
        """Enrich the outline with tool results to create final plan"""
        tool_info = ""
        if tool_results:
            tool_info = "\n\nAdditional Information from Tools:\n"
            for tool_name, result in tool_results.items():
                tool_info += f"\n{tool_name.upper()} Results:\n"
                tool_info += json.dumps(result, indent=2)

        prompt = f"""
You are a task planning assistant. Take the initial outline and enrich it with additional information to create a comprehensive, actionable plan.

Initial Outline:
{outline}

{tool_info}

Please create a detailed, step-by-step plan that incorporates the additional information where relevant. The plan should include:
1. Executive summary
2. Detailed steps with timelines (where applicable)
3. Required resources and tools
4. Potential risks and mitigation strategies
5. Success criteria

Format the response as a structured plan with clear sections and actionable items.
"""

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.6,
                max_tokens=2000
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(f"Error enriching plan: {str(e)}")
            return f"Error enriching plan: {str(e)}"

    async def generate_plan(self, goal: str, tools_manager: Any) -> Dict[str, Any]:
        """Generate complete plan using two-pass approach"""
        start_time = time.time()

        try:
            # Step 1: Generate initial outline
            logger.info("Generating initial outline...")
            outline = await self.generate_outline(goal)

            # Step 2: Determine and execute relevant tools
            logger.info("Determining relevant tools...")
            tool_results = {}

            # Simple heuristic to determine which tools to use
            goal_lower = goal.lower()
            if any(word in goal_lower for word in ["weather", "temperature", "forecast", "climate"]):
                tool_results["weather"] = await tools_manager.execute_tool("weather", city="New York")

            if any(word in goal_lower for word in ["research", "find", "search", "information", "latest", "current"]):
                # Extract search query from goal
                search_query = goal.replace("research", "").replace("find", "").replace("search for", "").strip()
                tool_results["web_search"] = await tools_manager.execute_tool("web_search", query=search_query or goal)

            # Step 3: Enrich outline with tool results
            logger.info("Enriching plan with tool results...")
            enriched_plan = await self.enrich_plan(outline, tool_results)

            processing_time = time.time() - start_time

            return {
                "outline": outline,
                "enriched_plan": enriched_plan,
                "tool_results": tool_results,
                "processing_time": processing_time,
                "tools_used": list(tool_results.keys())
            }

        except Exception as e:
            logger.error(f"Error in plan generation: {str(e)}")
            return {
                "error": str(e),
                "processing_time": time.time() - start_time
            }
