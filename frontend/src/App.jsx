import { useState } from 'react'
import ChatComponent from './components/ChatComponent'
import './App.css'

function App() {
  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1>🌤️ Weather Assistant</h1>
          <p>Ask me about the weather anywhere</p>
        </header>
        <ChatComponent />
      </div>
    </div>
  )
}

export default App
