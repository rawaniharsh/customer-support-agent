/**
 * API service for connecting to the support agent backend.
 */
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const chatAPI = {
  /**
   * Send a chat message to the agent
   */
  sendMessage: async (message, conversationId = null) => {
    const response = await api.post('/chat', {
      message,
      conversation_id: conversationId,
      include_context: true,
    });
    return response.data;
  },

  /**
   * Health check
   */
  healthCheck: async () => {
    const response = await api.get('/health');
    return response.data;
  },

  /**
   * Create a support ticket
   */
  createTicket: async (title, description, priority = 'medium') => {
    const response = await api.post('/create-ticket', {
      title,
      description,
      priority,
      customer_name: 'Customer',
      customer_email: 'customer@example.com',
    });
    return response.data;
  },

  /**
   * Get ticket information
   */
  getTicket: async (ticketId) => {
    const response = await api.get(`/tickets/${ticketId}`);
    return response.data;
  },

  /**
   * Get order information
   */
  getOrder: async (orderId) => {
    const response = await api.get(`/orders/${orderId}`);
    return response.data;
  },

  /**
   * Track order
   */
  trackOrder: async (orderId) => {
    const response = await api.get(`/orders/${orderId}/track`);
    return response.data;
  },

  /**
   * List available tools
   */
  listTools: async () => {
    const response = await api.get('/tools');
    return response.data;
  },
};

export default api;
