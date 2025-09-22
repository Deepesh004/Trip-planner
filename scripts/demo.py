#!/usr/bin/env python3
"""
Demo script to populate the database with example plans for testing
"""

import json
import sys
import os
from datetime import datetime, timedelta

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from models import Plan, ToolUsage
from database import create_db_and_tables, Session
from sqlmodel import select

def load_example_plans():
    """Load example plans from JSON file"""
    examples_file = os.path.join(os.path.dirname(__file__), '..', 'examples', 'example_plans.json')

    try:
        with open(examples_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ Example plans file not found")
        return []
    except json.JSONDecodeError:
        print("❌ Invalid JSON in example plans file")
        return []

def populate_database():
    """Populate database with example plans"""
    print("🚀 Populating database with example plans...")

    # Create tables
    create_db_and_tables()

    # Load example plans
    example_plans = load_example_plans()

    if not example_plans:
        print("❌ No example plans to load")
        return

    with Session() as session:
        # Check if plans already exist
        existing_plans = session.exec(select(Plan)).all()

        if existing_plans:
            print(f"⚠️  Database already contains {len(existing_plans)} plans")
            response = input("Do you want to clear existing data and reload? (y/N): ")
            if response.lower() != 'y':
                print("❌ Operation cancelled")
                return
            else:
                # Clear existing data
                session.exec("DELETE FROM toolusage")
                session.exec("DELETE FROM plan")
                session.commit()
                print("🗑️  Cleared existing data")

        # Add example plans
        for i, plan_data in enumerate(example_plans):
            # Adjust dates to be more recent
            created_at = datetime.fromisoformat(plan_data['created_at'].replace('Z', '+00:00'))
            created_at = created_at + timedelta(days=i)

            plan = Plan(
                goal=plan_data['goal'],
                outline=plan_data['outline'],
                enriched_plan=plan_data['enriched_plan'],
                tools_used=plan_data['tools_used'],
                processing_time=plan_data['processing_time'],
                created_at=created_at,
                updated_at=created_at,
                status='completed'
            )

            session.add(plan)
            session.commit()
            session.refresh(plan)

            # Add tool usage records
            if plan_data['tools_used']:
                tools = [tool.strip() for tool in plan_data['tools_used'].split(',')]
                for tool_name in tools:
                    tool_usage = ToolUsage(
                        plan_id=plan.id,
                        tool_name=tool_name,
                        tool_input=plan_data['goal'],
                        tool_output=f"Demo data for {tool_name}",
                        used_at=created_at
                    )
                    session.add(tool_usage)

        session.commit()

    print(f"✅ Successfully loaded {len(example_plans)} example plans")
    print("📊 Database populated with demo data")

if __name__ == "__main__":
    populate_database()
