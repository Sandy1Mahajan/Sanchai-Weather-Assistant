# 🌤️ Weather Assistant - AI-Powered Weather Query Application

A minimal, clean, and production-ready full-stack web application for answering weather queries using AI. Built with **React**, **FastAPI**, **LangChain**, and **OpenRouter**.

## 🎯 Overview

This application demonstrates:
- **Frontend**: React single-page application with real-time chat interface
- **Backend**: FastAPI server with async request handling
- **AI Integration**: LangChain ReAct agent that intelligently decides when to call weather tools
- **Smart Tool Use**: OpenWeatherMap integration for real-time weather data
- **LLM Provider**: OpenRouter for flexible LLM model selection

### 🔄 How It Works

```
User Query → React Frontend → FastAPI Backend → LangChain Agent
                                                      ↓
                                            [Agent Reasoning]
                                                      ↓
                                    Does query need weather data?
                                         ↙                    ↖
                                       YES                    NO
                                        ↓                      ↓
                            Call Weather Tool           Generate Response
                                    ↓
                        Fetch from OpenWeatherMap
                                    ↓
                        Format & Return to Frontend
```

## 📁 Project Structure

```
Sanchai Weather Assistant/
├── backend/
│   ├── main.py              # FastAPI app with /chat endpoint
│   ├── agent.py             # LangChain ReAct agent setup
│   ├── tools.py             # Weather tool implementation
│   ├── requirements.txt      # Python dependencies
│   └── .env.example          # Environment variables template
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatComponent.jsx       # Main chat UI component
│   │   │   └── ChatComponent.css       # Chat styles
│   │   ├── App.jsx           # Root React component
│   │   ├── App.css           # App styles
│   │   ├── index.jsx         # React entry point
│   │   └── index.css         # Global styles
│   ├── index.html            # HTML template
│   ├── package.json          # Node dependencies
│   ├── vite.config.js        # Vite bundler config
│   └── .env.example          # Environment variables template
│
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites

- **Node.js** 18+ (for frontend)
- **Python** 3.9+ (for backend)
- **API Keys**:
  - OpenRouter: https://openrouter.ai/ (for LLM)
  - OpenWeatherMap: https://openweathermap.org/api (for weather data)

### 1️⃣ Backend Setup

```bash
# Navigate to backend
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from template
cp .env.example .env

# Add your API keys to .env
# OPENROUTER_API_KEY=your_key_here
# OPENWEATHER_API_KEY=your_key_here

# Run the server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend will start at `http://localhost:8000`

### 2️⃣ Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create .env file from template
cp .env.example .env

# Run development server
npm run dev
```

The frontend will start at `http://localhost:5173`

### 3️⃣ Test the Application

1. Open `http://localhost:5173` in your browser
2. Try queries like:
   - "What's the weather in London?"
   - "Is it raining in Mumbai?"
   - "Weather for Paris today"

---

## 🏗️ Architecture Details

### Backend Components

#### **1. main.py - FastAPI Server**
- Provides `/chat` endpoint for frontend communication
- Handles CORS (Cross-Origin Resource Sharing)
- Async request processing
- Error handling and graceful error responses

**Key Endpoint:**
```
POST /chat
{
  "message": "What's the weather in Tokyo?"
}

Response:
{
  "response": "Weather in Tokyo:\nTemperature: 12°C (feels like 10°C)..."
}
```

#### **2. agent.py - LangChain Agent**
- Initializes LLM via OpenRouter
- Creates ReAct (Reasoning + Acting) agent
- Integrates weather tool
- Handles tool calling automatically

**Agent Flow:**
1. Receives user query
2. **Thinks**: Analyzes if weather tool is needed
3. **Acts**: Calls weather tool if necessary
4. **Responds**: Returns natural language answer

#### **3. tools.py - Weather Tool**
- Fetches real-time weather data from OpenWeatherMap
- Extracts city name intelligently
- Formats response with:
  - Temperature (°C)
  - "Feels like" temperature
  - Weather description
  - Humidity
  - Wind speed

---

### Frontend Components

#### **ChatComponent.jsx - Main Chat Interface**
- Real-time message display
- Async API communication
- Loading states
- Error handling
- Message history with icons

**Features:**
- User messages (👤) and AI responses (🤖)
- Loading indicator (⏳)
- Error messages (⚠️)
- Disabled input during loading
- Smooth animations

---

## 🔧 Environment Variables

### Backend (.env)

```env
# OpenRouter API (get from https://openrouter.ai/keys)
OPENROUTER_API_KEY=sk-or-...

# OpenWeatherMap API (get from https://openweathermap.org/api)
OPENWEATHER_API_KEY=your_key_here

# Server Settings
HOST=0.0.0.0
PORT=8000
```

### Frontend (.env)

```env
# Backend API URL
VITE_BACKEND_URL=http://localhost:8000
```

---

## 📦 Dependencies

### Backend
- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **langchain** - Agent framework
- **langchain-openrouter** - OpenRouter integration
- **httpx** - Async HTTP client
- **python-dotenv** - Environment variable management

### Frontend
- **react** - UI library
- **axios** - HTTP client
- **vite** - Build tool

---

## 🧠 How the LLM Agent Works

The application uses LangChain's **ReAct** (Reasoning + Acting) pattern:

1. **Observation**: Agent reads the user message
2. **Thought**: Agent decides if it needs to use the weather tool
3. **Action**: If needed, calls the weather tool with the city name
4. **Observation**: Gets weather data back
5. **Thought**: Formats the response naturally
6. **Final Answer**: Sends response to user

**Example Flow:**
```
User: "What's the weather in Sydney?"
    ↓
Agent Thought: "This is a weather query, I need to call the weather tool"
    ↓
Agent Action: call_weather_tool("Sydney")
    ↓
Tool Result: "Temperature: 24°C, sunny..."
    ↓
Agent Final Answer: "It's 24°C in Sydney with sunny skies today!"
```

---

## 🌐 API Endpoints

### Health Check
```
GET /health

Response:
{
  "status": "ok"
}
```

### Chat Endpoint
```
POST /chat

Request Body:
{
  "message": "string"
}

Response:
{
  "response": "string"
}
```

---

## 🐛 Troubleshooting

### Backend Issues

**Issue**: `ModuleNotFoundError: No module named 'langchain_openrouter'`
- **Solution**: Run `pip install langchain-openrouter`

**Issue**: `APIError from OpenRouter`
- **Solution**: Check your OpenRouter API key in `.env`

**Issue**: `City not found` error
- **Solution**: Ensure city name is spelled correctly (e.g., "London", not "londoon")

### Frontend Issues

**Issue**: `CORS error from backend`
- **Solution**: Ensure backend is running and CORS is enabled in main.py

**Issue**: `Cannot GET /chat`
- **Solution**: Verify backend URL in `.env` is correct (http://localhost:8000)

**Issue**: Input field not responding
- **Solution**: Check browser console for errors, ensure backend is healthy

---

## 🎓 Code Quality Features

✅ **Clean Code**
- Well-documented functions
- Clear variable names
- Separated concerns (agent, tools, API)

✅ **Error Handling**
- Try-catch blocks for API calls
- Graceful error messages
- User-friendly error UI

✅ **Performance**
- Async/await in FastAPI
- Efficient HTTP requests
- Optimized React renders

✅ **Security**
- Environment variables for secrets
- CORS properly configured
- Input validation

---

## 🚢 Production Deployment

### Backend (using Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

### Frontend (static build)
```bash
npm run build
# Deploy dist/ folder to web server
```

---

## 📚 Key Concepts

### LangChain Agent
A machine learning agent that:
- Receives goals/queries
- Plans actions using reasoning
- Calls tools as needed
- Returns results

### Tool Use Pattern
The agent can automatically:
- Detect when a tool is needed
- Call the tool with appropriate parameters
- Incorporate results into reasoning

### OpenRouter
Unified LLM API that:
- Provides access to multiple models
- Handles authentication
- Routes requests efficiently

---

## 🤝 Testing

### Manual Testing Queries
```
1. "What's the weather in London?"
2. "Tell me the weather for Tokyo"
3. "Is it cold in Berlin?"
4. "How's the weather in New York?"
5. "Weather forecast for Paris"
6. "What's the temperature in Dubai?"
```

### Testing Error Cases
```
1. Empty message → Should show input validation
2. Invalid city → Agent should handle gracefully
3. Backend down → Frontend shows connection error
4. Missing API keys → Backend returns error message
```

---

## 📝 Notes

- The application uses `openrouter/auto` which automatically selects the best available model
- Weather data is fetched in real-time from OpenWeatherMap
- All API calls have timeout protection (30s frontend, default backend)
- The agent has a max of 5 iterations to prevent infinite loops

---

## 📄 License

Built for internship technical assessment.

---

## 👨‍💻 Development Tips

1. **Debugging Frontend**: Open browser DevTools → Network tab to see API calls
2. **Debugging Backend**: Run with `--reload` flag to see logs
3. **Testing Agent**: Modify `verbose=True` in `agent.py` to see agent reasoning
4. **API Keys**: Never commit `.env` files - use `.env.example` as template

---

## 🎯 What Makes This Production-Ready

✅ Proper separation of concerns (frontend/backend)  
✅ Environment-based configuration  
✅ Error handling and user feedback  
✅ Clean, readable code with comments  
✅ RESTful API design  
✅ Responsive UI with loading states  
✅ CORS and security best practices  
✅ Async operations for performance  
✅ Tool-use pattern for AI agents  
✅ Comprehensive documentation  

---

**Built with ❤️ for your technical assessment. Good luck!**
