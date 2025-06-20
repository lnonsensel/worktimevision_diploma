import axios from 'axios';

export const API_BASE = process.env.REACT_APP_API_BASE || 'http://localhost:8000';
const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL,
  timeout: parseInt(process.env.REACT_APP_API_TIMEOUT, 10),
  headers: {
    'Content-Type': 'application/json',
  }
});

api.interceptors.request.use(config => {
  const user = JSON.parse(localStorage.getItem('user'));
  if (user && user.token) {
    config.headers.Authorization = `Bearer ${user.token}`;
  }
  return config;
});

export default api;