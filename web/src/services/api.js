// API service for connecting frontend to backend
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

class ApiService {
  constructor() {
    this.baseURL = API_BASE_URL;
  }

  // Generic request method
  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;

    const config = {
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  }

  // Content-related API methods
  async getContent() {
    return this.request('/content');
  }

  async getContentById(id) {
    return this.request(`/content/${id}`);
  }

  async searchContent(query, level = null) {
    const params = new URLSearchParams({ q: query });
    if (level) params.append('level', level);
    return this.request(`/content/search?${params.toString()}`);
  }

  // User progress API methods
  async getUserProgress(userId) {
    return this.request(`/users/${userId}/progress`);
  }

  async updateUserProgress(userId, contentId, status = 'completed') {
    return this.request(`/users/${userId}/progress`, {
      method: 'POST',
      body: JSON.stringify({ content_id: contentId, status }),
    });
  }

  // Simulation API methods
  async getSimulations() {
    return this.request('/simulations');
  }

  // AI query API method
  async queryAI(query, context = null, userId = null) {
    return this.request('/ai/query', {
      method: 'POST',
      body: JSON.stringify({
        query,
        context: context || '',
        user_id: userId || ''
      }),
    });
  }
}

export default new ApiService();