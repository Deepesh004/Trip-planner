from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session
from typing import List
import logging
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from database import create_db_and_tables, get_session
from models import Plan, ToolUsage, PlanCreate
from tools import ToolManager
from llm_client import LLMClient

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="AI Agent Task Planner",
    description="A comprehensive task planning system with LLM orchestration and tool integration",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
tools_manager = ToolManager()

# Initialize LLM client with error handling
try:
    llm_client = LLMClient()
    print("✅ OpenAI client initialized successfully")
except Exception as e:
    print(f"⚠️  OpenAI client initialization failed: {e}")
    print("   This is expected if OPENAI_API_KEY is not set")
    print("   You can still use the demo features without an API key")
    llm_client = None

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    create_db_and_tables()
    logger.info("Database initialized")

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Agent Task Planner API",
        "version": "1.0.0",
        "endpoints": {
            "plans": "/plans",
            "create_plan": "/plans (POST)",
            "health": "/health"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": "2024-01-01T00:00:00Z"}

@app.post("/plans", response_model=Plan)
async def create_plan(plan_request: PlanCreate, session: Session = Depends(get_session)):
    """Create a new task plan"""
    goal = plan_request.goal
    if not goal.strip():
        raise HTTPException(status_code=400, detail="Goal cannot be empty")

    try:
        logger.info(f"Creating plan for goal: {goal}")

        # Check if LLM client is available
        if llm_client is None:
            raise HTTPException(
                status_code=503,
                detail="OpenAI API key not configured. Please set OPENAI_API_KEY in your .env file or run the setup script."
            )

        # Generate plan using LLM client
        plan_data = await llm_client.generate_plan(goal, tools_manager)

        if "error" in plan_data:
            raise HTTPException(status_code=500, detail=plan_data["error"])

        # Create plan record
        plan = Plan(
            goal=goal,
            outline=plan_data["outline"],
            enriched_plan=plan_data["enriched_plan"],
            processing_time=plan_data["processing_time"],
            tools_used=",".join(plan_data["tools_used"]),
            status="completed"
        )

        session.add(plan)
        session.commit()
        session.refresh(plan)

        # Store tool usage records
        for tool_name, result in plan_data["tool_results"].items():
            tool_usage = ToolUsage(
                plan_id=plan.id,
                tool_name=tool_name,
                tool_input=goal,  # Simplified for demo
                tool_output=str(result)
            )
            session.add(tool_usage)

        session.commit()
        logger.info(f"Plan created successfully with ID: {plan.id}")

        return plan

    except Exception as e:
        logger.error(f"Error creating plan: {str(e)}")
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/plans", response_model=List[Plan])
async def get_plans(
    skip: int = 0,
    limit: int = 10,
    session: Session = Depends(get_session)
):
    """Get all plans with pagination"""
    plans = session.query(Plan).offset(skip).limit(limit).all()
    return plans

@app.get("/plans/{plan_id}", response_model=Plan)
async def get_plan(plan_id: int, session: Session = Depends(get_session)):
    """Get a specific plan by ID"""
    plan = session.query(Plan).filter(Plan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    return plan

@app.get("/plans/{plan_id}/tool-usage", response_model=List[ToolUsage])
async def get_plan_tool_usage(plan_id: int, session: Session = Depends(get_session)):
    """Get tool usage for a specific plan"""
    plan = session.query(Plan).filter(Plan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    tool_usages = session.query(ToolUsage).filter(ToolUsage.plan_id == plan_id).all()
    return tool_usages

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
