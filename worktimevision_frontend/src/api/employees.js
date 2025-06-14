import api from './index';

export const getEmployees = async () => {
  try {
    const response = await api.get('/api/v1/employees');
    return response.data;
  } catch (error) {
    console.error('Error fetching employees:', error);
    throw error;
  }
};

export const getEmployee = async (id) => {
  try {
    const response = await api.get(`/api/v1/employees/${id}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching employee:', error);
    throw error;
  }
};

export const createEmployee = async (employeeData) => {
  try {
    const response = await api.post('/api/v1/employees', employeeData);
    return response.data;
  } catch (error) {
    console.error('Error creating employee:', error);
    throw error;
  }
};

export const updateEmployee = async (id, employeeData) => {
  try {
    const response = await api.put(`/api/v1/employees/${id}`, employeeData);
    return response.data;
  } catch (error) {
    console.error('Error updating employee:', error);
    throw error;
  }
};

export const deleteEmployee = async (id) => {
  try {
    const response = await api.delete(`/api/v1/employees/${id}`);
    return response.data;
  } catch (error) {
    console.error('Error deleting employee:', error);
    throw error;
  }
};

export const getEmployeeActivity = async (id, period = 'daily') => {
  try {
    const response = await api.get(`/api/v1/actions/activity/${id}?period=${period}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching employee activity:', error);
    throw error;
  }
};