import api from './index';

export const login = async (username, password) => {
  const response = await api.post('/api/v1/auth/login', { username, password });
  return response.data;
};

export const getUserProfile = async () => {
  const response = await api.get('/api/v1/users/me');
  return response.data;
};