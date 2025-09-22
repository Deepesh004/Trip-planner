from sqlmodel import SQLModel, create_engine, Session
from models import Plan, ToolUsage

# Database configuration
DATABASE_URL = "sqlite:///./task_planner.db"

# Create engine
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    """Create database tables"""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Get database session"""
    with Session(engine) as session:
        yield session
