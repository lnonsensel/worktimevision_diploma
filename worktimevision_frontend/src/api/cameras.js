import api from './index';

export const getCameras = async () => {
  try {
    const response = await api.get('/api/v1/cameras/');
    return response.data;
  } catch (error) {
    console.error('Error fetching cameras:', error);
    throw error;
  }
};

export const createCamera = async (cameraData) => {
  try {
    const response = await api.post('/api/v1/cameras', cameraData);
    return response.data;
  } catch (error) {
    console.error('Error creating camera:', error);
    throw error;
  }
};

export const updateCamera = async (id, cameraData) => {
  try {
    const response = await api.put(`/api/v1/cameras/${id}`, cameraData);
    return response.data;
  } catch (error) {
    console.error('Error updating camera:', error);
    throw error;
  }
};

export const deleteCamera = async (id) => {
  try {
    const response = await api.delete(`/api/v1/cameras/${id}`);
    return response.data;
  } catch (error) {
    console.error('Error deleting camera:', error);
    throw error;
  }
};