const API_BASE_URL = 'http://localhost:8000';

export const classifyNews = async (text) => {
  const response = await fetch(`${API_BASE_URL}/predict`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ text }),
  });

  if (!response.ok) {
    throw new Error('API request failed');
  }

  return response.json();
};