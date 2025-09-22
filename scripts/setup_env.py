#!/usr/bin/env python3
"""
Environment setup script for AI Agent Task Planner
"""

import os
import sys
from pathlib import Path

def setup_environment():
    """Set up environment variables for the application"""

    backend_dir = Path(__file__).parent.parent / "backend"
    env_file = backend_dir / ".env"

    print("🔧 AI Agent Task Planner - Environment Setup")
    print("=" * 50)

    # Check if .env file exists
    if env_file.exists():
        print("✅ .env file already exists")
        with open(env_file, 'r') as f:
            content = f.read()
            if 'OPENAI_API_KEY' in content:
                print("✅ OpenAI API key already configured")
            else:
                print("⚠️  .env file exists but OpenAI API key not set")
    else:
        print("📝 Creating .env file from template...")
        env_example = backend_dir / ".env.example"

        if env_example.exists():
            with open(env_example, 'r') as f:
                content = f.read()

            with open(env_file, 'w') as f:
                f.write(content)

            print("✅ .env file created from template")
        else:
            print("❌ .env.example template not found")
            return False

    # Check for OpenAI API key
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        print("\n🔑 OpenAI API Key Setup:")
        print("-" * 30)
        print("To use AI features, you need an OpenAI API key:")
        print("1. Go to https://platform.openai.com/api-keys")
        print("2. Create a new API key")
        print("3. Add it to your .env file:")
        print("   OPENAI_API_KEY=your_key_here")

        # Ask user if they want to enter it now
        response = input("\nDo you have an OpenAI API key to enter now? (y/n): ").lower().strip()

        if response == 'y':
            api_key = input("Enter your OpenAI API key: ").strip()
            if api_key:
                # Update .env file
                with open(env_file, 'r') as f:
                    lines = f.readlines()

                # Update or add OPENAI_API_KEY
                key_found = False
                for i, line in enumerate(lines):
                    if line.startswith('OPENAI_API_KEY='):
                        lines[i] = f'OPENAI_API_KEY={api_key}\n'
                        key_found = True
                        break

                if not key_found:
                    lines.append(f'OPENAI_API_KEY={api_key}\n')

                with open(env_file, 'w') as f:
                    f.writelines(lines)

                print("✅ OpenAI API key saved to .env file")
                return True
            else:
                print("❌ No API key entered")
                return False
        else:
            print("ℹ️  Skipping API key setup for now")
            return False
    else:
        print("✅ OpenAI API key found in environment")
        return True

def test_configuration():
    """Test the current configuration"""
    print("\n🧪 Testing Configuration:")
    print("-" * 30)

    # Test database
    try:
        sys.path.append(str(Path(__file__).parent.parent / "backend"))
        from database import create_db_and_tables
        create_db_and_tables()
        print("✅ Database: OK")
    except Exception as e:
        print(f"❌ Database: {e}")
        return False

    # Test tools
    try:
        from tools import ToolManager
        tools_manager = ToolManager()
        print("✅ Tools: OK")
    except Exception as e:
        print(f"❌ Tools: {e}")
        return False

    # Test OpenAI (if configured)
    try:
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            from openai import AsyncOpenAI
            client = AsyncOpenAI(api_key=openai_key)
            print("✅ OpenAI: OK")
        else:
            print("⚠️  OpenAI: Not configured (optional for demo)")
    except Exception as e:
        print(f"❌ OpenAI: {e}")
        return False

    return True

def main():
    """Main setup function"""
    print("🚀 AI Agent Task Planner Setup")
    print("=" * 50)

    # Setup environment
    if setup_environment():
        print("\n✅ Environment setup completed!")

    # Test configuration
    if test_configuration():
        print("\n🎉 Configuration test passed!")
        print("\nNext steps:")
        print("1. For demo (no API keys): python scripts/demo_mock.py")
        print("2. For full AI features: python backend/main.py")
        print("3. For web UI: cd frontend && npm run dev")
    else:
        print("\n⚠️  Some configuration issues found")
        print("Check the error messages above and fix them")

if __name__ == "__main__":
    main()
