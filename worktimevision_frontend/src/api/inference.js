export const fetchStream = async (cameraId) => {
  try {
    const response = await fetch(`api/v1/inference/${cameraId}`);
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    if (!response.body) {
      throw new Error('ReadableStream not supported in this browser');
    }
    
    return response.body;
  } catch (error) {
    console.error('Failed to fetch video stream:', error);
    throw error;
  }
};