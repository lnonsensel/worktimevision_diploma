import api from './index';

export const generateReport = async (type, requestData) => {
  const response = await api.post(`/api/v1/reports/generate/${type}`, requestData);
  return response.data;
};

export const downloadReport = async (url) => {
  const response = await api.get(url, { responseType: 'blob' });
  return response.data;
};

export const getHeatmapData = async (employeeId, date) => {
  const response = await api.get(`/api/v1/reports/heatmap/${employeeId}?date=${date}`);
  return response.data;
};