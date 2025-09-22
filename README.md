# 🤖 AI Agent Task Planner

A comprehensive full-stack task planning application that uses AI to create detailed, actionable plans with integrated research tools.

## ✨ Features

- **Two-Pass AI Planning**: Generate initial outlines, then enrich with tool results
- **Tool Integration**: Web search and weather APIs for research
- **Modern Web UI**: React frontend with Tailwind CSS
- **Database Persistence**: SQLite with SQLModel ORM
- **RESTful API**: FastAPI backend with automatic documentation
- **Real-time Updates**: Live plan generation and history

## 🚀 Quick Start

### Option 1: Demo Mode (No API Keys Required)

```bash
# Run the demo with mock data
cd ai-agent-task-planner
python scripts/demo_mock.py
```

### Option 2: Full AI Mode (Requires OpenAI API Key)

1. **Set up environment:**
   ```bash
   cd ai-agent-task-planner
   python scripts/setup_env.py
   ```

2. **Start the backend:**
   ```bash
   cd backend
   python main.py
   ```

3. **Start the frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

4. **Open your browser:**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- OpenAI API key (for AI features)

## 🛠️ Installation

1. **Clone and navigate:**
   ```bash
   git clone <repository-url>
   cd ai-agent-task-planner
   ```

2. **Install Python dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Install Node dependencies:**
   ```bash
   cd frontend
   npm install
   ```

4. **Set up environment variables:**
   ```bash
   python scripts/setup_env.py
   ```

## 🎯 Usage

1. **Create a Goal**: Enter what you want to accomplish
2. **AI Planning**: The system generates an outline and enriches it with research
3. **Tool Integration**: Automatically uses web search for research goals, weather data for location-based planning
4. **View Results**: See your comprehensive plan with actionable steps
5. **History**: Access all your previous plans

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the `backend` directory:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo

# Optional: Tool API Keys
SERPAPI_KEY=your_serpapi_key_here
OPENWEATHER_API_KEY=your_openweather_api_key_here

# Database
DATABASE_URL=sqlite:///./task_planner.db

# Server
HOST=0.0.0.0
PORT=8000
DEBUG=true
```

### API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /plans` - Create new plan
- `GET /plans` - List all plans
- `GET /plans/{id}` - Get specific plan
- `GET /plans/{id}/tool-usage` - Get tool usage for plan

## 🏗️ Architecture

### Backend (FastAPI)
- **LLM Client**: OpenAI integration with two-pass planning
- **Tool Manager**: Web search and weather API integration
- **Database**: SQLite with SQLModel ORM
- **API**: RESTful endpoints with automatic OpenAPI docs

### Frontend (React)
- **NewGoal**: Goal input and plan creation
- **ViewPlan**: Display generated plans
- **History**: Plan history and management
- **Responsive Design**: Mobile-friendly UI

### Tools Integration
- **Web Search**: Research and information gathering
- **Weather API**: Location-based planning assistance
- **Intelligent Detection**: Automatic tool selection based on goal content

## 📁 Project Structure

```
ai-agent-task-planner/
├── backend/                 # FastAPI backend
│   ├── main.py             # Main application
│   ├── llm_client.py       # AI integration
│   ├── tools.py            # Tool management
│   ├── models.py           # Database models
│   ├── database.py         # Database setup
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   └── App.jsx         # Main app
│   ├── package.json        # Node dependencies
│   └── vite.config.js      # Build configuration
├── scripts/                # Utility scripts
│   ├── setup_env.py        # Environment setup
│   ├── demo_mock.py        # Demo without API keys
│   └── test_basic.py       # Basic functionality test
└── README.md              # This file
```

## 🧪 Testing

```bash
# Basic functionality test
python scripts/test_basic.py

# Demo with mock data
python scripts/demo_mock.py

# Environment setup
python scripts/setup_env.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Troubleshooting

### Common Issues

1. **"OpenAI API key not configured"**
   - Run `python scripts/setup_env.py` to set up your API key
   - Or use `python scripts/demo_mock.py` for demo mode

2. **"Frontend not connecting to backend"**
   - Ensure both servers are running
   - Check that API calls use correct URLs (http://localhost:8000)

3. **"Database errors"**
   - The database is created automatically on startup
   - Check file permissions in the backend directory

4. **"Module not found" errors**
   - Run `pip install -r backend/requirements.txt`
   - Run `npm install` in the frontend directory

### Getting Help

- Check the console output for error messages
- Verify all services are running on correct ports
- Ensure environment variables are properly set

## 🎉 Demo Goals to Try

- "Research the best smartphones under $500 with good cameras"
- "Plan a weekend hiking trip to nearby mountains"
- "Learn React.js for frontend development"
- "Find healthy meal prep recipes for weight loss"
- "Compare electric cars under $40,000"

---

**Happy Planning!** 🎯
