# 🌤️ Weather Assistant - Running Guide

## ✅ Current Status

**Backend (FastAPI + LangChain)**
- 🟢 Running on: `http://localhost:8000`
- 🤖 Mode: LangChain Agent with Tool Calling
- 🛠️ Tools: Weather tool with demo data
- Demo Cities: London, Paris, Tokyo, New York, Sydney, Dubai, Mumbai, Berlin, Pune

**Frontend (React + Vite)**
- 🟢 Running on: `http://localhost:5173`
- UI: Clean chat interface
- Status: Connected to backend

---

## 🚀 How to Use

### Starting the Application

**Option 1: Using Start-Process (Current Setup)**
```powershell
# Terminal 1 - Backend
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'c:\Sanchai Weather Assistant\backend'; python main.py"

# Terminal 2 - Frontend
cd "c:\Sanchai Weather Assistant\frontend"
npm run dev
```

**Option 2: Quick Restart Scripts**
```powershell
# Run backend
& "c:\Sanchai Weather Assistant\run-backend.bat"

# Run frontend (in another terminal)
& "c:\Sanchai Weather Assistant\run-frontend.bat"
```

---

## 💬 Test Queries

Try these in the frontend UI:

✅ "What's the weather in Pune?"
✅ "Weather of Mumbai today"
✅ "Is it raining in London?"
✅ "Tell me the weather for Tokyo"
✅ "How's the weather in Sydney?"
✅ "Weather in Berlin"

The LangChain agent will:
1. Understand your natural language query
2. Detect the city name
3. Call the weather tool
4. Return a formatted response

---

## 🔧 Backend Architecture

### LangChain Agent Flow

```
User Query
    ↓
FastAPI /chat endpoint
    ↓
LangChain Agent receives query
    ↓
Agent analyzes: "Is this a weather query?"
    ↓
If YES → Call weather_tool(city_name)
    ↓
Weather tool returns data
    ↓
LLM formats natural response
    ↓
Response sent to frontend
```

### Key Files

- **main.py**: FastAPI server with /chat endpoint
- **agent.py**: LangChain agent setup with tool calling
- **tools.py**: Weather tool definition (@tool decorator)
- **.env**: Configuration (API keys, mode)

---

## 📦 Dependencies Installed

### Backend
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
langchain==0.1.13
langchain-community==0.0.20
python-dotenv==1.0.0
pydantic==2.5.0
httpx==0.25.2
requests==2.31.0
```

### Frontend
```
react@18.2.0
vite@5.4.21
axios@1.6.0
```

---

## 🎯 API Endpoints

### Health Check
```bash
GET http://localhost:8000/health

Response:
{
  "status": "ok",
  "service": "weather-assistant",
  "mode": "langchain"
}
```

### Chat Endpoint
```bash
POST http://localhost:8000/chat

Request:
{
  "message": "What's the weather in London?"
}

Response:
{
  "response": "Weather in London:\n🌡️ Temperature: 8°C (feels like 5°C)\n☁️ Condition: Rainy\n💧 Humidity: 72%\n💨 Wind Speed: 4.2 m/s"
}
```

---

## 🔑 API Keys Setup

### For Production (with OpenRouter)

1. Get OpenRouter API key from: https://openrouter.ai/
2. Update `.env`:
   ```env
   OPENROUTER_API_KEY=your_key_here
   ```
3. The agent will now use real LLM calls

### Demo Mode (Current)
- Set `OPENROUTER_API_KEY=demo` in `.env`
- Uses mock weather data
- No API keys required

---

## 🐛 Troubleshooting

### Backend won't start
```powershell
# Check if port 8000 is in use
Get-NetTcpConnection -LocalPort 8000

# Kill the process
Get-Process | Where-Object {$_.Name -like "*python*"} | Stop-Process -Force
```

### Frontend won't connect to backend
- Ensure `VITE_BACKEND_URL=http://localhost:8000` in frontend/.env
- Check both servers are running
- Clear browser cache (Ctrl+Shift+Delete)

### Agent not responding properly
- Check backend logs for errors
- Verify `.env` configuration
- Try a different query phrasing

---

## 📝 Example Conversation Flow

**User**: "What's the weather in Pune?"

**Backend Process**:
1. Receives query in /chat endpoint
2. Passes to LangChain agent
3. Agent recognizes weather intent + city = "Pune"
4. Agent calls `get_weather_tool("Pune")`
5. Tool returns: "Weather in Pune: 22°C, pleasant, 60% humidity..."
6. Agent formats response naturally
7. Sends back to frontend

**Frontend**: Displays response in chat bubbles

---

## 🎨 UI Features

✅ Real-time chat display
✅ Loading indicators
✅ Error handling
✅ Smooth animations
✅ Responsive design
✅ Message history

---

## 🚀 Next Steps (Optional)

1. **Add Real Weather API**:
   - Replace demo data with OpenWeatherMap API
   - Add error handling for failed requests

2. **Add More Tools**:
   - Forecast tool
   - Air quality tool
   - UV index tool

3. **Improve UI**:
   - Weather icons/emojis
   - Temperature visualization
   - Location search dropdown

4. **Deploy**:
   - Backend: Heroku, AWS, or Railway
   - Frontend: Vercel, Netlify

---

## 📞 Support

Check these endpoints for debugging:
- `/health` - Server status
- Backend console - Agent reasoning (enable verbose mode)
- Browser console - Frontend errors

---

**App is ready! 🎉 Visit http://localhost:5173**
