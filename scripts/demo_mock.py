#!/usr/bin/env python3
"""
Demo script showing the AI Agent Task Planner functionality with mock data.
This demonstrates the complete workflow without requiring real API keys.
"""

import sys
import os
import asyncio
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from database import create_db_and_tables, get_session
from models import Plan, ToolUsage
from tools import ToolManager
from llm_client import LLMClient

class MockLLMClient(LLMClient):
    """Mock LLM client for demonstration purposes"""

    def __init__(self):
        # Don't call super().__init__() to avoid API key requirement
        pass

    async def generate_outline(self, goal: str) -> str:
        """Generate a mock outline"""
        return f"""AI Agent Task Planner - Outline for: {goal}

1. MAIN OBJECTIVES
   - Understand the goal and break it down into actionable components
   - Research relevant information and gather resources
   - Create a structured plan with clear milestones

2. KEY STEPS
   - Step 1: Analyze the goal and identify key requirements
   - Step 2: Research available tools and resources
   - Step 3: Create detailed action items with timelines
   - Step 4: Identify potential challenges and solutions
   - Step 5: Establish success criteria and evaluation methods

3. POTENTIAL CHALLENGES
   - Time constraints and resource limitations
   - Technical complexity and learning curves
   - External dependencies and coordination requirements

4. REQUIRED RESOURCES
   - Access to relevant information sources
   - Tools and software for implementation
   - Time allocation and scheduling
   - Collaboration with team members if applicable"""

    async def enrich_plan(self, outline: str, tool_results: dict) -> str:
        """Generate a mock enriched plan"""
        tool_info = ""
        if tool_results:
            tool_info = "\n\nADDITIONAL INFORMATION FROM TOOLS:\n"
            for tool_name, result in tool_results.items():
                tool_info += f"\n{tool_name.upper()} Results:\n"
                tool_info += f"Found relevant information: {result.get('message', 'Data retrieved successfully')}\n"

        return f"""AI Agent Task Planner - Comprehensive Plan

{outline}

{tool_info}

DETAILED IMPLEMENTATION PLAN:

EXECUTIVE SUMMARY
This comprehensive plan addresses the goal through systematic analysis, research, and structured execution.

DETAILED STEPS WITH TIMELINES:
1. Week 1: Analysis and Research Phase
   - Day 1-2: Goal analysis and requirement gathering
   - Day 3-5: Research and information collection
   - Day 6-7: Initial planning and resource identification

2. Week 2: Development and Implementation Phase
   - Day 8-10: Core development and implementation
   - Day 11-12: Testing and quality assurance
   - Day 13-14: Review and adjustments

REQUIRED RESOURCES:
- Research materials and documentation
- Development tools and software
- Time allocation: 2-3 weeks
- Team collaboration if applicable

POTENTIAL RISKS AND MITIGATION:
- Risk: Technical challenges
  Mitigation: Allocate buffer time and seek expert consultation
- Risk: Resource constraints
  Mitigation: Prioritize essential features and use available alternatives
- Risk: Timeline delays
  Mitigation: Regular progress monitoring and adjustments

SUCCESS CRITERIA:
- All planned objectives achieved within timeline
- Quality standards met and validated
- Stakeholder satisfaction and feedback incorporated
- Documentation completed and maintained

MONITORING AND EVALUATION:
- Weekly progress reviews
- Milestone tracking and reporting
- Quality metrics and testing results
- Continuous improvement and adjustments"""

    async def generate_plan(self, goal: str, tools_manager) -> dict:
        """Generate complete plan using mock data"""
        import time
        start_time = time.time()

        # Generate outline
        outline = await self.generate_outline(goal)

        # Mock tool results
        tool_results = {}
        goal_lower = goal.lower()

        if any(word in goal_lower for word in ["weather", "temperature", "forecast", "climate"]):
            tool_results["weather"] = {
                "message": "Weather data retrieved successfully",
                "temperature": "22°C",
                "condition": "Partly cloudy",
                "location": "Current location"
            }

        if any(word in goal_lower for word in ["research", "find", "search", "information", "latest", "current"]):
            tool_results["web_search"] = {
                "message": "Web search completed successfully",
                "results_count": 5,
                "top_sources": ["Official documentation", "Research papers", "Expert blogs"]
            }

        # Enrich plan
        enriched_plan = await self.enrich_plan(outline, tool_results)

        processing_time = time.time() - start_time

        return {
            "outline": outline,
            "enriched_plan": enriched_plan,
            "tool_results": tool_results,
            "processing_time": processing_time,
            "tools_used": list(tool_results.keys())
        }

async def demo_task_planner():
    """Demonstrate the task planner with sample goals"""
    print("🤖 AI Agent Task Planner - Demo")
    print("=" * 60)

    # Initialize database
    create_db_and_tables()
    print("✅ Database initialized")

    # Sample goals to demonstrate
    sample_goals = [
        "Plan a weekend hiking trip to the mountains",
        "Research the latest developments in artificial intelligence",
        "Create a meal plan for a healthy diet this week"
    ]

    # Initialize mock LLM client
    llm_client = MockLLMClient()
    tools_manager = ToolManager()

    for i, goal in enumerate(sample_goals, 1):
        print(f"\n🎯 Demo {i}: {goal}")
        print("-" * 40)

        try:
            # Generate plan
            plan_data = await llm_client.generate_plan(goal, tools_manager)

            print(f"✅ Plan generated in {plan_data['processing_time']:.2f} seconds")
            print(f"📋 Tools used: {', '.join(plan_data['tools_used']) if plan_data['tools_used'] else 'None'}")

            # Show outline preview
            outline_lines = plan_data['outline'].split('\n')[:3]
            print("📝 Outline preview:")
            for line in outline_lines:
                if line.strip():
                    print(f"   {line}")

            print("...")

            # Show enriched plan preview
            enriched_lines = plan_data['enriched_plan'].split('\n')[:3]
            print("📋 Enriched plan preview:")
            for line in enriched_lines:
                if line.strip():
                    print(f"   {line}")

            print("...")

        except Exception as e:
            print(f"❌ Error: {e}")

    print("\n" + "=" * 60)
    print("🎉 Demo completed successfully!")
    print("\nTo use with real AI:")
    print("1. Get an OpenAI API key from https://platform.openai.com/api-keys")
    print("2. Copy backend/.env.example to backend/.env")
    print("3. Add your OPENAI_API_KEY to the .env file")
    print("4. Run: python backend/main.py")

if __name__ == "__main__":
    asyncio.run(demo_task_planner())
