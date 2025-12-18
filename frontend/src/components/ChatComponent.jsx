import { useState } from 'react'
import axios from 'axios'
import './ChatComponent.css'

const BACKEND_URL = import.meta.env.VITE_BACKEND_URL || 'http://localhost:8000'

function ChatComponent() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSend = async (e) => {
    e.preventDefault()

    if (!input.trim()) {
      return
    }

    // Add user message to chat
    const userMessage = { type: 'user', text: input }
    setMessages((prev) => [...prev, userMessage])
    setInput('')
    setError('')
    setLoading(true)

    try {
      // Send message to backend
      const response = await axios.post(
        `${BACKEND_URL}/chat`,
        { message: input },
        { timeout: 30000 }
      )

      // Add AI response to chat
      const aiMessage = {
        type: 'ai',
        text: response.data.response,
      }
      setMessages((prev) => [...prev, aiMessage])
    } catch (err) {
      // Handle errors gracefully
      const errorMessage = {
        type: 'error',
        text: err.response?.data?.detail || 'Failed to get response. Please try again.',
      }
      setMessages((prev) => [...prev, errorMessage])
      setError('Connection error. Make sure backend is running.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="chat-container">
      {/* Messages area */}
      <div className="messages">
        {messages.length === 0 && (
          <div className="welcome">
            <p>👋 Welcome! Ask me about the weather in any city.</p>
            <p style={{ marginTop: '10px', fontSize: '12px', opacity: 0.6 }}>
              Example: "What's the weather in New York?"
            </p>
          </div>
        )}
        {messages.map((msg, idx) => (
          <div key={idx} className={`message message-${msg.type}`}>
            <span className="message-icon">
              {msg.type === 'user' && '👤'}
              {msg.type === 'ai' && '🤖'}
              {msg.type === 'error' && '⚠️'}
            </span>
            <span className="message-text">{msg.text}</span>
          </div>
        ))}
        {loading && (
          <div className="message message-loading">
            <span className="message-icon">⏳</span>
            <span className="message-text">Thinking...</span>
          </div>
        )}
      </div>

      {/* Error message */}
      {error && <div className="error-banner">{error}</div>}

      {/* Input area */}
      <form onSubmit={handleSend} className="input-area">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask about weather..."
          disabled={loading}
          className="input-field"
        />
        <button
          type="submit"
          disabled={loading || !input.trim()}
          className="send-button"
        >
          {loading ? '⏳' : '📤'}
        </button>
      </form>
    </div>
  )
}

export default ChatComponent
