import React, { useState, useRef, useEffect } from 'react';
import { Send, AlertCircle, CheckCircle2, Loader } from 'lucide-react';
import { chatAPI } from '../services/api';
import '../styles/Chat.css';

export default function ChatInterface() {
  const [messages, setMessages] = useState([
    {
      id: '0',
      role: 'assistant',
      content: 'Hello! 👋 I\'m your customer support agent. How can I help you today?',
      timestamp: new Date(),
      intent: null,
      confidence: null,
      escalated: false,
      ticketId: null,
    },
  ]);

  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [apiStatus, setApiStatus] = useState('checking');
  const [error, setError] = useState(null);
  const messagesEndRef = useRef(null);

  // Check API health on mount
  useEffect(() => {
    const checkHealth = async () => {
      try {
        const health = await chatAPI.healthCheck();
        if (health.status === 'healthy') {
          setApiStatus('healthy');
        } else {
          setApiStatus('degraded');
        }
      } catch (err) {
        setApiStatus('error');
        setError('Cannot connect to backend. Is the server running?');
      }
    };

    checkHealth();
  }, []);

  // Auto-scroll to bottom
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();

    if (!input.trim() || isLoading || apiStatus === 'error') {
      return;
    }

    // Add user message
    const userMessage = {
      id: Date.now().toString(),
      role: 'user',
      content: input,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);
    setError(null);

    try {
      // Call API
      const response = await chatAPI.sendMessage(input);

      // Add assistant message
      const assistantMessage = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: response.response,
        timestamp: new Date(),
        intent: response.intent,
        confidence: response.confidence,
        escalated: response.escalated,
        ticketId: response.ticket_id,
        metadata: response.metadata,
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (err) {
      const errorMessage = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: `Error: ${err.response?.data?.detail || err.message || 'Failed to get response'}`,
        timestamp: new Date(),
        isError: true,
      };

      setMessages((prev) => [...prev, errorMessage]);
      setError(err.response?.data?.detail || err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const handleEscalate = async () => {
    const escalationMessage = {
      id: Date.now().toString(),
      role: 'user',
      content: 'I need to escalate this issue to a human agent.',
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, escalationMessage]);
    setIsLoading(true);

    try {
      const response = await chatAPI.sendMessage('Please escalate this issue to a human agent.');
      const assistantMessage = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: response.response,
        timestamp: new Date(),
        escalated: response.escalated,
        ticketId: response.ticket_id,
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (err) {
      const errorMessage = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: 'Error escalating ticket. Please try again.',
        timestamp: new Date(),
        isError: true,
      };

      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="chat-container">
      {/* Header */}
      <div className="chat-header">
        <div className="header-content">
          <h1>🤖 Support Agent</h1>
          <p>Powered by LangGraph & Open-Source LLMs</p>
        </div>
        <div className={`status-badge status-${apiStatus}`}>
          {apiStatus === 'healthy' && '✓ Connected'}
          {apiStatus === 'degraded' && '⚠ Degraded'}
          {apiStatus === 'error' && '✗ Disconnected'}
          {apiStatus === 'checking' && '..'}
        </div>
      </div>

      {/* Error Alert */}
      {error && (
        <div className="error-alert">
          <AlertCircle size={20} />
          <span>{error}</span>
        </div>
      )}

      {/* Messages */}
      <div className="messages-container">
        {messages.map((message) => (
          <div key={message.id} className={`message message-${message.role}`}>
            <div className="message-content">
              {message.isError && <AlertCircle className="message-icon error" size={16} />}
              <div className="message-text">{message.content}</div>

              {/* Metadata */}
              {message.role === 'assistant' && message.metadata && (
                <div className="message-metadata">
                  <div className="metadata-row">
                    <span className="metadata-label">Intent:</span>
                    <span className="metadata-value">{message.intent}</span>
                  </div>
                  <div className="metadata-row">
                    <span className="metadata-label">Confidence:</span>
                    <span className="metadata-value">
                      {(message.confidence * 100).toFixed(1)}%
                    </span>
                  </div>
                  {message.escalated && (
                    <div className="metadata-row escalated">
                      <AlertCircle size={14} />
                      <span>Escalated to support queue</span>
                    </div>
                  )}
                  {message.ticketId && (
                    <div className="metadata-row">
                      <CheckCircle2 size={14} className="ticket-icon" />
                      <span>Ticket: {message.ticketId}</span>
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        ))}

        {isLoading && (
          <div className="message message-assistant message-loading">
            <Loader size={20} className="spinner" />
            <span>Processing your request...</span>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="input-area">
        <form onSubmit={handleSendMessage} className="input-form">
          <div className="input-wrapper">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask me anything..."
              disabled={isLoading || apiStatus === 'error'}
              className="chat-input"
            />
            <button
              type="submit"
              disabled={isLoading || !input.trim() || apiStatus === 'error'}
              className="send-button"
            >
              <Send size={20} />
            </button>
          </div>
        </form>

        <div className="action-buttons">
          <button
            onClick={handleEscalate}
            disabled={isLoading}
            className="escalate-button"
          >
            🆙 Escalate to Human
          </button>
        </div>
      </div>
    </div>
  );
}
