#!/usr/bin/env python3
"""
Basic test script to verify the AI Agent Task Planner functionality
without requiring API keys.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from database import create_db_and_tables
from models import Plan, ToolUsage
from tools import ToolManager
import asyncio

async def test_basic_functionality():
    """Test basic functionality without API keys"""
    print("🧪 Testing AI Agent Task Planner - Basic Functionality")
    print("=" * 60)

    # Test 1: Database initialization
    print("1. Testing database initialization...")
    try:
        create_db_and_tables()
        print("✅ Database tables created successfully")
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

    # Test 2: Tool manager initialization
    print("\n2. Testing tool manager...")
    try:
        tools_manager = ToolManager()
        print("✅ Tool manager initialized successfully")

        # Test tool execution without API keys (should return error messages)
        web_result = await tools_manager.execute_tool("web_search", query="test")
        weather_result = await tools_manager.execute_tool("weather", city="test")

        print(f"   Web search result: {type(web_result)}")
        print(f"   Weather result: {type(weather_result)}")

    except Exception as e:
        print(f"❌ Tool manager error: {e}")
        return False

    # Test 3: Model creation
    print("\n3. Testing model creation...")
    try:
        # Create a sample plan
        plan = Plan(
            goal="Test goal for basic functionality",
            outline="1. Step 1\n2. Step 2\n3. Step 3",
            enriched_plan="Detailed plan with steps and considerations",
            processing_time=1.5,
            tools_used="none",
            status="completed"
        )

        print("✅ Plan model created successfully")
        print(f"   Goal: {plan.goal}")
        print(f"   Status: {plan.status}")

    except Exception as e:
        print(f"❌ Model creation error: {e}")
        return False

    print("\n" + "=" * 60)
    print("🎉 All basic tests passed!")
    print("\nTo run the full application:")
    print("1. Set up your API keys in backend/.env")
    print("2. Run: python backend/main.py")
    print("3. Run: npm run dev (in frontend directory)")
    print("4. Visit: http://localhost:5173")

    return True

if __name__ == "__main__":
    # Run the async test
    success = asyncio.run(test_basic_functionality())
    sys.exit(0 if success else 1)
